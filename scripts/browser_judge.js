// Browser-tool helper. Supply an authenticated tab and one locally tested claim.
// The caller persists each result locally. Nothing here reads browser credentials.
function checkEntry(entry) {
  const [id, slug, size, digest, source] = entry
  if (!Number.isSafeInteger(id) || id < 1 || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug))
    throw Error("Invalid problem")
  const bytes = encodeURIComponent(source).replace(/%([0-9A-F]{2})/g, (_, hex) => String.fromCharCode(parseInt(hex, 16)))
  let h = 2166136261
  for (const c of bytes) h = Math.imul(h ^ c.charCodeAt(0), 16777619)
  if (size !== bytes.length || digest !== (h >>> 0).toString(16).padStart(8, "0"))
    throw Error("Invalid source fingerprint")
  return "https://leetcode.com/problems/" + slug + "/"
}

function browserBlock(text) {
  if (/verify you are human|security verification|complete the captcha|additional verification required|安全验证|验证您是人类|验证您不是自动程序/i.test(text))
    return "captcha"
  if (/submitting too frequently|too many requests|rate limit exceeded|提交过于频繁|请求过于频繁/i.test(text))
    return "rate_limit"
  return null
}

function parseVerdict(entry, url, snapshot, panes) {
  const prefix = checkEntry(entry) + "submissions/"
  if (!url.startsWith(prefix) || !snapshot.includes("All Submissions")) return null
  const submission = url.slice(prefix.length).match(/^([1-9]\d*)\/?(?:[?#].*)?$/)?.[1]
  const detail = snapshot.split("All Submissions").at(-1)
  const [id, slug, size, fingerprint, source] = entry
  // LeetCode renders each line with its line number. Compare the full source,
  // including the trailing newline, before attributing either success or failure.
  if (!submission || !panes.some(pane => {
    if (pane === source) return true
    const lines = pane.split("\n")
    return lines.every((line, i) => line.startsWith(String(i + 1))) &&
      lines.map((line, i) => line.slice(String(i + 1).length)).join("\n") === source
  })) return null
  const failures = {
    "Wrong Answer": "WA", "Time Limit Exceeded": "TLE", "Runtime Error": "RE",
    "Memory Limit Exceeded": "MLE", "Compile Error": "CE"
  }
  for (const [label, status] of Object.entries(failures))
    if (detail.includes("generic: " + label)) return {status}
  const tests = detail.match(/(\d+)\s*\/\s*(\d+)\s*testcases passed/)
  if (!detail.includes("generic: Accepted") || !tests || tests[1] !== tests[2] || !Number(tests[1]))
    return null
  const metrics = {}
  for (const [field, label, unit] of [["runtime_ms", "Runtime", "ms"], ["memory_mb", "Memory", "MB"]]) {
    const value = detail.match(new RegExp(label + String.raw`(?:[\s:\-]|generic|text)*(\d+(?:\.\d+)?)(?:[\s:\-]|generic|text)*` + unit + "\\b", "i"))
    if (value) metrics[field] = Number(value[1])
  }
  return {status: "Accepted", receipt: [id, tests[1] + "/" + tests[2], slug, submission, fingerprint, size, metrics]}
}

async function readVerdict(tab, entry) {
  const page = tab.playwright
  const inspect = async () => parseVerdict(entry, await tab.url(), await page.domSnapshot(),
    await Promise.all((await page.getByRole("code").all()).map(pane => pane.innerText())))
  const first = await inspect()
  if (first) return first
  const more = page.getByText("View more", {exact: true})
  if (await more.isVisible()) {
    await more.click()
    return await inspect()
  }
  return null
}

async function checkHistory(tab, entry) {
  // Read only. A timeout never triggers another Submit.
  const history = checkEntry(entry) + "submissions/"
  const page = tab.playwright
  if (await tab.url() === history) await tab.reload()
  else await tab.goto(history)
  const outcome = page.getByText(/^(No data|Accepted|Wrong Answer|Time Limit Exceeded|Runtime Error|Memory Limit Exceeded|Compile Error)$/)
  await outcome.first().waitFor({state: "visible", timeout: 12000}).catch(() => {})
  const text = await page.domSnapshot()
  const block = browserBlock(text)
  if (block) return {status: block}
  if (await tab.url() !== history || !text.includes("User Menu")) return {status: "unknown"}
  if (await page.getByText("No data", {exact: true}).isVisible())
    return {status: "unknown", history: "empty"}
  // Open the latest visible result. Older entries require an explicit history review.
  if (await outcome.first().isVisible()) {
    await outcome.first().click()
    await page.getByText("All Submissions", {exact: true}).waitFor({state: "visible", timeout: 12000})
    const result = await readVerdict(tab, entry)
    if (result) return result
  }
  return {status: "unknown"}
}

async function judgeInBrowser(tab, {entry, token}) {
  const url = checkEntry(entry)
  if (!token) throw Error("Missing reservation")
  const [id, , , , source] = entry
  const page = tab.playwright
  const button = name => page.getByRole("button", {name, exact: true})
  let submitted = false
  const result = data => ({id, token, submitted, ...data})
  try {
    const prompt = browserBlock(await page.domSnapshot())
    if (prompt) return result({status: prompt})
    if (await tab.url() !== url) await tab.goto(url)
    await page.getByRole("heading", {name: new RegExp("^" + id + "\\.")})
      .waitFor({state: "visible", timeout: 15000})
    const editor = page.getByRole("textbox", {name: "Code editor"})
    await editor.waitFor({state: "visible", timeout: 12000})
    if (!await button("Python3").first().isVisible() || !await button("User Menu").isVisible())
      throw Error("Check sign-in and Python3 selection")
    await editor.click()
    await editor.press("Control+a")
    await tab.clipboard.writeText(source)
    await editor.press("Control+v")
    await editor.press("Control+a")
    await tab.clipboard.writeText("")
    await editor.press("Control+c")
    if (await tab.clipboard.readText() !== source) throw Error("Editor changed the source")
    if (await page.getByText("Expected", {exact: true}).first().isVisible())
      throw Error("Previous sample result still visible. Reopen the problem.")
    await button("Run").click()
    await page.getByText("Expected", {exact: true}).first()
      .waitFor({state: "visible", timeout: 20000}).catch(() => {})
    const sample = await page.domSnapshot()
    const block = browserBlock(sample)
    if (block) return result({status: block})
    if (/Wrong Answer|Runtime Error|Compile Error|Time Limit Exceeded|Memory Limit Exceeded/.test(sample))
      return result({status: "sample_failed"})
    if (!sample.includes("Run finished: Accepted") &&
        !["Accepted", "Expected", "Output", "Case 1"].every(s => sample.includes("generic: " + s)))
      throw Error("No verified sample result")
    submitted = true
    await button("Submit").click()
    await page.getByText("All Submissions", {exact: true}).waitFor({state: "visible", timeout: 20000})
    await page.getByText(/^\d+\s*\/\s*\d+\s*testcases passed$/).first()
      .waitFor({state: "visible", timeout: 12000}).catch(() => {})
    const verdict = await readVerdict(tab, entry)
    if (verdict) return result(verdict)
  } catch (error) {
    const block = browserBlock(await page.domSnapshot())
    if (block) return result({status: block})
    if (!submitted) throw error
  }
  const block = browserBlock(await page.domSnapshot())
  if (block) return result({status: block})
  try {
    return result(await checkHistory(tab, entry))
  } catch {
    return result({status: "unknown"})
  }
}

if (typeof module !== "undefined")
  module.exports = {checkEntry, browserBlock, parseVerdict, judgeInBrowser, checkHistory}

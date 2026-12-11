// Offline only. These fixtures never connect to LeetCode.
const test = require("node:test")
const assert = require("node:assert/strict")
const {checkEntry, parseVerdict, browserBlock, judgeInBrowser} = require("../scripts/browser_judge.js")

const entry = [1, "two-sum", 5, "4f9f2cab", "hello"]
const url = checkEntry(entry) + "submissions/123/"
const accepted = "All Submissions\ngeneric: Accepted\n2 / 2 testcases passed\n- generic: Runtime\n- generic: 0 ms\n- generic: Memory\n- generic: 13.7 MB"

test("correct page, exact source, complete official verdict and measured fields", () => {
  const result = parseVerdict(entry, url, accepted, ["1hello"])
  assert.deepEqual(result, {status: "Accepted", receipt:
    [1, "2/2", "two-sum", "123", "4f9f2cab", 5, {runtime_ms: 0, memory_mb: 13.7}]})
  assert.deepEqual(parseVerdict(entry, url, accepted.replace("Accepted", "Wrong Answer"), ["hello"]), {status: "WA"})
})

test("unrelated submissions, incomplete counts and wrong code cannot be accepted", () => {
  for (const [link, text, source] of [
    [url.replace("two-sum", "other"), accepted, "hello"],
    [url.replace("/123", ""), accepted, "hello"],
    [url, accepted.replace("2 / 2", "1 / 2"), "hello"],
    [url, accepted, "hello "], [url, "Run finished: Accepted", "hello"]
  ]) assert.equal(parseVerdict(entry, link, text, [source]), null)
  assert.throws(() => checkEntry([...entry.slice(0, 4), "changed"]))
  assert.equal(browserBlock("You are submitting too frequently"), "rate_limit")
  assert.equal(browserBlock("Verify you are human"), "captcha")
  assert.equal(browserBlock("正在进行安全验证"), "captcha")
  assert.equal(browserBlock("提交过于频繁"), "rate_limit")
})

function fixture(sample) {
  let current = "", clipboard = "", code = "", submits = 0
  const locator = name => ({
    first() { return this },
    async waitFor() { if (name === "All Submissions") throw Error("timeout") },
    async isVisible() { return name !== "Expected" },
    async click() { if (name === "Submit") submits++ },
    async press(key) {
      if (key === "Control+v") code = clipboard
      if (key === "Control+c") clipboard = code
    }
  })
  const tab = {
    url: async () => current, goto: async url => { current = url },
    clipboard: {writeText: async value => {clipboard = value}, readText: async () => clipboard},
    playwright: {
      getByText: locator, getByRole: (_, options) => locator(options.name),
      domSnapshot: async () => current.endsWith("submissions/") ? "User Menu\nNo data" : sample
    }
  }
  return {tab, submits: () => submits}
}

test("timeouts trigger a history check and never a second submission", async () => {
  const {tab, submits} = fixture("Run finished: Accepted")
  const result = await judgeInBrowser(tab, {entry, token: "job"})
  assert.equal(submits(), 1)
  assert.equal(result.status, "unknown")
  assert.equal(result.history, "empty")
  assert.equal(await tab.url(), checkEntry(entry) + "submissions/")
})

test("failed samples and platform prompts prevent submission", async () => {
  for (const [sample, status] of [["Wrong Answer", "sample_failed"], ["Too many requests", "rate_limit"],
    ["Security verification", "captcha"]]) {
    const {tab, submits} = fixture(sample)
    const result = await judgeInBrowser(tab, {entry, token: "job"})
    assert.equal(result.status, status)
    assert.equal(submits(), 0)
  }
})

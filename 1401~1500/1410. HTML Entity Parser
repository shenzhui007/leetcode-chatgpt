class Solution:
    def entityParser(self, text: str) -> str:
        replacements = {
            '&quot;': '"', '&apos;': "'", '&amp;': '&',
            '&gt;': '>', '&lt;': '<', '&frasl;': '/',
        }
        result = []
        i = 0
        while i < len(text):
            if text[i] == '&':
                end = text.find(';', i + 1, i + 7)
                entity = text[i:end + 1] if end != -1 else ''
                if entity in replacements:
                    result.append(replacements[entity])
                    i = end + 1
                    continue
            result.append(text[i])
            i += 1
        return ''.join(result)

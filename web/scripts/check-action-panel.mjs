// Run with node web/scripts/check-action-panel.mjs after npm ci in web/.
import assert from "node:assert/strict"
import { readFileSync, readdirSync } from "node:fs"
import { fileURLToPath } from "node:url"
import { createElement } from "react"
import { renderToStaticMarkup } from "react-dom/server"
import { createServer } from "vite"

const parts = new URL("../src/content/parts/", import.meta.url)
const claude = "irm https://claude.ai/install.ps1 | iex"
const expected = new Map([
  ["s1-agy-install-01", "irm https://antigravity.google/cli/install.ps1 | iex"],
  ["s1-cli-install-02", claude],
  ["s1-cli-install-03", 'powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"'],
  ["s2-review-07", claude],
])

// Use the app's JSX transform and aliases without opening a listening port.
const vite = await createServer({
  root: fileURLToPath(new URL("../", import.meta.url)),
  server: { middlewareMode: true, hmr: false, watch: null },
  optimizeDeps: { noDiscovery: true },
})
try {
  const { ActionPanel } = await vite.ssrLoadModule("/src/components/ActionPanel.tsx")
  let buttons = 0
  const manual = []
  for (const file of readdirSync(parts).filter(name => name.endsWith(".json"))) {
    const part = JSON.parse(readFileSync(new URL(file, parts), "utf8"))
    for (const { id, action } of part.slides) {
      for (const item of action?.items ?? []) {
        if (item.kind !== "copy") continue
        // Isolate each item so a neighboring macOS button can't mask a missing button.
        const html = renderToStaticMarkup(createElement(ActionPanel, { action: { ...action, items: [item] } }))
        if (expected.get(id) === item.value) {
          manual.push(id)
          assert.doesNotMatch(html, /<button\b/, id)
          assert.match(html, /드래그해서 복사\(Ctrl\+C\)/, id)
          assert.match(html, /<input\b[^>]*\breadonly=""/i, id)
          assert.ok(html.includes(`value="${item.value.replaceAll('"', "&quot;")}"`), id)
        } else {
          assert.equal(html.match(/<button\b/g)?.length, 1, id)
          assert.doesNotMatch(html, /<input\b|드래그해서 복사/, id)
          buttons++
        }
      }
    }
  }
  assert.deepEqual(manual.sort(), [...expected.keys()].sort())
  console.log(`ActionPanel: ${manual.length} manual fields, ${buttons} copy buttons`)
} finally {
  await vite.close()
}

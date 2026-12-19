import katex from 'katex'

// 与 _latex_unified_preamble.tex 中的常用宏保持一致
export const katexMacros: Record<string, string> = {
  '\\dd': '\\,\\mathrm{d}',
  '\\R': '\\mathbb{R}',
  '\\N': '\\mathbb{N}',
  '\\Z': '\\mathbb{Z}',
  '\\Q': '\\mathbb{Q}',
  '\\C': '\\mathbb{C}',
  '\\e': '\\mathrm{e}',
  '\\ii': '\\mathrm{i}',
  '\\eps': '\\varepsilon',
  '\\sgn': '\\operatorname{sgn}',
  '\\arccot': '\\operatorname{arccot}',
  '\\diag': '\\operatorname{diag}',
  '\\rank': '\\operatorname{rank}',
  '\\supp': '\\operatorname{supp}',
  '\\Span': '\\operatorname{span}',
  '\\Tr': '\\operatorname{Tr}',
  // packages KaTeX lacks
  '\\mathds': '\\mathbb{#1}',
  '\\dddot': '\\overset{\\boldsymbol{\\cdots}}{#1}',
  '\\cnum': '\\text{\\textcircled{#1}}',
  '\\circled': '\\text{\\textcircled{#1}}',
  '\\xLongrightarrow': '\\xRightarrow',
  '\\xLongleftarrow': '\\xLeftarrow',
  '\\xLongleftrightarrow': '\\xLeftrightarrow',
  '\\dbar': '\\text{đ}',
  '\\dj': 'đ',
  '\\RP': '\\mathbb{RP}',
  '\\CP': '\\mathbb{CP}',
  '\\fint': '\\rlap{\\text{--}}\\int',
  '\\joinrel': '\\mkern-3mu',
  '\\vdotswithin': '\\vdots',
}

const IGNORE_HEADER_RE = /\b(?:VPBadge|header-anchor|footnote-ref|ignore-header)\b/
const NON_LINEAR_TEX_RE = /\\(?:d?frac|cfrac|tfrac|binom|overset|underset|sum|int|prod|lim|sqrt)\b/

function escapeHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}

export function renderMath() {
  if (typeof document === 'undefined') return
  document.querySelectorAll<HTMLElement>('.tex-math:not([data-rendered])').forEach((el) => {
    const tex = el.dataset.tex ?? el.textContent ?? ''
    el.dataset.tex = tex
    try {
      katex.render(tex, el, {
        displayMode: el.classList.contains('tex-display'),
        throwOnError: false,
        strict: false,
        trust: false,
        macros: { ...katexMacros },
      })
    } catch {
      el.textContent = tex
    }
    el.dataset.rendered = '1'
  })
}

export function formatHeadingForOutline(
  el: Element | undefined,
  fallbackTitle: string,
): { html: string | null; title: string } {
  if (!el || typeof document === 'undefined') {
    return { html: null, title: fallbackTitle }
  }

  let hasMath = false
  let html = ''
  let plain = ''

  const walk = (node: Node) => {
    if (node.nodeType === 3) {
      const text = node.textContent ?? ''
      html += escapeHtml(text)
      plain += text
      return
    }
    if (node.nodeType !== 1) return

    const child = node as HTMLElement
    const cls = typeof child.className === 'string' ? child.className : ''
    if (IGNORE_HEADER_RE.test(cls)) return

    if (child.classList.contains('tex-math')) {
      hasMath = true
      const rawTex =
        child.dataset.tex ??
        child.querySelector('annotation[encoding="application/x-tex"]')?.textContent ??
        child.textContent ??
        ''
      const outlineTex = rawTex.replace(/\\dfrac\b/g, '\\frac')
      try {
        const rendered = katex.renderToString(outlineTex, {
          displayMode: false,
          throwOnError: false,
          strict: false,
          trust: false,
          macros: { ...katexMacros },
        })
        html += rendered
        if (NON_LINEAR_TEX_RE.test(rawTex)) {
          plain += rawTex
        } else {
          const tmp = document.createElement('span')
          tmp.innerHTML = rendered
          const text = (tmp.querySelector('.katex-html')?.textContent ?? rawTex)
            .replace(/\u200b/g, '')
            .replace(/\u00a0/g, ' ')
          plain += text
        }
      } catch {
        html += escapeHtml(rawTex)
        plain += rawTex
      }
      return
    }

    child.childNodes.forEach(walk)
  }

  el.childNodes.forEach(walk)

  if (!hasMath) {
    return { html: null, title: fallbackTitle }
  }
  return { html, title: plain.trim() }
}

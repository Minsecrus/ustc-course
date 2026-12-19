import DefaultTheme from 'vitepress/theme'
import { useRoute } from 'vitepress'
import { nextTick, onMounted, watch } from 'vue'
import katex from 'katex'
import 'katex/contrib/mhchem'
import 'katex/dist/katex.min.css'
import './custom.css'

// 与 _latex_unified_preamble.tex 中的常用宏保持一致
const macros = {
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

function renderMath() {
  if (typeof document === 'undefined') return
  document.querySelectorAll<HTMLElement>('.tex-math:not([data-rendered])').forEach((el) => {
    const tex = el.textContent ?? ''
    try {
      katex.render(tex, el, {
        displayMode: el.classList.contains('tex-display'),
        throwOnError: false,
        strict: false,
        trust: false,
        macros: { ...macros },
      })
    } catch {
      el.textContent = tex
    }
    el.dataset.rendered = '1'
  })
}

export default {
  extends: DefaultTheme,
  setup() {
    const route = useRoute()
    onMounted(renderMath)
    watch(() => route.path, () => nextTick(renderMath))
  },
}

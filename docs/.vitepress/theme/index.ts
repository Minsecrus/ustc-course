import DefaultTheme from 'vitepress/theme'
import { type EnhanceAppContext, useRoute } from 'vitepress'
import { nextTick, onMounted, watch } from 'vue'
import 'katex/contrib/mhchem'
import 'katex/dist/katex.min.css'
import './custom.css'
import { renderMath } from './math'

export default {
  extends: DefaultTheme,
  enhanceApp({ router }: EnhanceAppContext) {
    if (typeof window === 'undefined') return
    // VitePress intercepts clicks before its first page module has loaded.
    // An early navigation would hydrate the destination against the previous HTML.
    let initialPath: string | undefined
    router.onBeforeRouteChange = (to) => {
      if (router.route.component) return
      initialPath ??= to
      if (to !== initialPath) {
        window.location.assign(window.location.origin + to)
        return false
      }
    }
  },
  setup() {
    const route = useRoute()
    onMounted(renderMath)
    watch(() => route.path, () => nextTick(renderMath))
  },
}

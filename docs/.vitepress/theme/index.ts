import DefaultTheme from 'vitepress/theme'
import { useRoute } from 'vitepress'
import { nextTick, onMounted, watch } from 'vue'
import 'katex/contrib/mhchem'
import 'katex/dist/katex.min.css'
import './custom.css'
import { renderMath } from './math'

export default {
  extends: DefaultTheme,
  setup() {
    const route = useRoute()
    onMounted(renderMath)
    watch(() => route.path, () => nextTick(renderMath))
  },
}

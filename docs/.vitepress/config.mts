import { defineConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'
import markdownItKatex from '@vscode/markdown-it-katex'

const __dirname = path.dirname(new URL(import.meta.url).pathname).replace(/^\/([A-Za-z]:)/, '$1')
const sidebarPath = path.join(__dirname, 'sidebar.generated.json')
const repoPath = path.join(__dirname, 'repo.json')

const sidebar = fs.existsSync(sidebarPath)
  ? JSON.parse(fs.readFileSync(sidebarPath, 'utf-8'))
  : {}

const repoInfo = fs.existsSync(repoPath)
  ? JSON.parse(fs.readFileSync(repoPath, 'utf-8'))
  : { repo: 'OWNER/ustc-course', branch: 'main' }

const githubUrl = `https://github.com/${repoInfo.repo}`

// GitHub Pages 项目站点部署在 /<repo>/ 子路径下；用自定义域名部署在根路径时设 DOCS_BASE=/
const base = process.env.DOCS_BASE ?? `/${String(repoInfo.repo).split('/')[1] ?? ''}/`.replace(/\/+$/, '/')

export default defineConfig({
  base,
  head: [['link', { rel: 'icon', type: 'image/svg+xml', href: base + 'book.svg' }]],
  lang: 'zh-CN',
  title: 'USTC 历年试卷库',
  description: '中国科学技术大学历年试卷、课程笔记、专题练习和复习导读，提供在线阅读、文字版 PDF 与 LaTeX 源码。',
  cleanUrls: true,
  ignoreDeadLinks: true,
  vite: {
    resolve: {
      alias: [
        {
          find: /^.*\/VPDocOutlineItem\.vue$/,
          replacement: path.join(__dirname, 'theme/components/OutlineItem.vue'),
        },
      ],
    },
  },
  markdown: {
    // 公式在浏览器端用 KaTeX 渲染：构建期只输出 TeX 源码（v-pre 让 Vue 原样跳过）。
    // 构建期渲染（MathJax SVG 或 KaTeX HTML）会把 9.5 MB 的 Markdown 膨胀到数百 MB，构建必然 OOM。
    // 这里只借用 @vscode/markdown-it-katex 的 $ / $$ 解析规则，渲染规则全部替换。
    config: (md) => {
      const katexPlugin = (markdownItKatex as any).default ?? markdownItKatex
      md.use(katexPlugin, { throwOnError: false })
      const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      const inline = (tokens: any[], idx: number) =>
        `<span class="tex-math" v-pre>${esc(tokens[idx].content)}</span>`
      const display = (tokens: any[], idx: number) =>
        `<div class="tex-math tex-display" v-pre>${esc(tokens[idx].content)}</div>\n`
      md.renderer.rules.math_inline = inline
      md.renderer.rules.math_inline_block = display
      md.renderer.rules.math_inline_bare_block = display
      md.renderer.rules.math_block = display
    },
    // 试卷文本里常见 "{...}"（分值、集合等），不能被当成 markdown-it-attrs 属性语法
    attrs: { disable: true },
  },
  themeConfig: {
    siteTitle: 'USTC 历年试卷库',
    sidebarMenuLabel: '课程目录',
    returnToTopLabel: '回到顶部',
    sidebar,
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索全站', buttonAriaLabel: '搜索课程、试卷与笔记' },
          modal: {
            noResultsText: '未找到相关资料',
            resetButtonTitle: '清除搜索条件',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' },
          },
        },
      },
    },
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一页', next: '下一页' },
    lastUpdated: { text: '最后更新' },
    socialLinks: [
      { icon: 'github', link: githubUrl },
    ],
    footer: {
      message: 'by Minsecrus',
    },
  },
})

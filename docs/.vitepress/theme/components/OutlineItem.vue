<script setup lang="ts">
import { computed } from 'vue'
import { formatHeadingForOutline } from '../math'

interface OutlineMenuItem {
  element?: Element
  title: string
  link: string
  level?: number
  children?: OutlineMenuItem[]
}

const props = defineProps<{
  headers: OutlineMenuItem[]
  root?: boolean
}>()

const items = computed(() =>
  props.headers.map((header) => ({
    header,
    formatted: formatHeadingForOutline(header.element, header.title),
  })),
)

function onClick(e: Event) {
  const link = e.currentTarget as HTMLAnchorElement
  const id = link.href.split('#')[1]
  const heading = id ? document.getElementById(decodeURIComponent(id)) : null
  heading?.focus({ preventScroll: true })
}
</script>

<template>
  <ul class="VPDocOutlineItem" :class="root ? 'root' : 'nested'">
    <li v-for="{ header, formatted } in items" :key="header.link">
      <a
        v-if="formatted.html !== null"
        class="outline-link"
        :href="header.link"
        @click="onClick"
        :title="formatted.title"
        v-html="formatted.html"
      />
      <a
        v-else
        class="outline-link"
        :href="header.link"
        @click="onClick"
        :title="header.title"
      >{{ header.title }}</a>
      <template v-if="header.children?.length">
        <OutlineItem :headers="header.children" />
      </template>
    </li>
  </ul>
</template>

<style scoped>
.root {
  position: relative;
  z-index: 1;
}

.nested {
  padding-right: 16px;
  padding-left: 16px;
}

.outline-link {
  display: block;
  line-height: 32px;
  font-size: 14px;
  font-weight: 400;
  color: var(--vp-c-text-2);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: color 0.5s;
}

.outline-link:hover,
.outline-link.active {
  color: var(--vp-c-text-1);
  transition: color 0.25s;
}

.outline-link.nested {
  padding-left: 13px;
}
</style>

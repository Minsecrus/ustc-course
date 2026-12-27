<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'
import catalog from '../../materials.generated.json'

const query = ref('')
const kind = ref('')
const kinds = ['', ...new Set(catalog.map(row => row.kind))]
const results = computed(() => {
  const tokens = query.value.trim().toLowerCase().split(/\s+/)
  return catalog.filter(row => {
    const text = [row.title, row.group, ...row.courses, row.kind, row.summary].join(' ').toLowerCase()
    return (!kind.value || row.kind === kind.value) && tokens.every(token => text.includes(token))
  })
})
const groups = computed(() => {
  const grouped = new Map<string, typeof catalog>()
  for (const row of results.value) {
    if (!grouped.has(row.group)) grouped.set(row.group, [])
    grouped.get(row.group)!.push(row)
  }
  return Array.from(grouped)
})
</script>

<template>
  <div class="catalog">
    <div class="filters">
      <input v-model="query" type="search" aria-label="搜索资料" placeholder="课程或关键词" />
      <select v-model="kind" aria-label="资料类型">
        <option v-for="k in kinds" :key="k" :value="k">{{ k || '全部类型' }}</option>
      </select>
    </div>
    <p v-if="!results.length" role="status">
      没有符合条件的资料。
      <button @click="query = ''; kind = ''">清除筛选</button>
    </p>
    <section v-for="[group, rows] in groups" :key="group">
      <h2>{{ group }}</h2>
      <a v-for="row in rows" :key="row.link" class="entry" :href="withBase(row.link)">
        {{ row.title }}
      </a>
    </section>
  </div>
</template>

<style scoped>
.filters { display: flex; gap: 10px; margin-top: 24px; }
input, select {
  height: 40px;
  padding: 0 12px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
}
input { flex: 1; min-width: 0; }
select { appearance: auto; cursor: pointer; }
input:focus, select:focus { border-color: var(--vp-c-brand-1); }
button { color: var(--vp-c-brand-1); }
.catalog h2 {
  border: none;
  padding: 0;
  margin: 24px 0 4px;
  font-size: 18px;
  line-height: 28px;
}
.entry { display: block; padding: 5px 0; text-decoration: none; }
.entry:hover { text-decoration: underline; }
</style>

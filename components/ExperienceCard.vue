<script setup lang="ts">
import type { Experience } from '~/data/portfolio'

defineProps<{ experience: Experience }>()
</script>

<template>
  <article class="case-card" :class="{ featured: experience.featured }">
    <div class="case-index">{{ experience.index }}</div>
    <div class="case-content">
      <div class="case-meta">
        <span
          v-for="(item, index) in experience.eyebrow"
          :key="item"
          :class="{ status: index === 0 && experience.featured }"
        >{{ item }}</span>
      </div>
      <h3 class="pre-line">{{ experience.title }}</h3>
      <p class="case-summary">{{ experience.summary }}</p>
      <div class="impact-grid">
        <div v-for="impact in experience.impacts" :key="impact.label">
          <span>{{ impact.label }}</span>
          <p>{{ impact.description }}</p>
        </div>
      </div>
      <NuxtLink class="case-link" :to="`/projects/#${experience.id}`">
        {{ experience.id === 'accounts' ? 'Accounts' : 'Creator Hub' }} 상세 사례
        <span aria-hidden="true">→</span>
      </NuxtLink>
    </div>
  </article>
</template>

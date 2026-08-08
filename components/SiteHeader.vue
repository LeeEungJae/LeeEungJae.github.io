<script setup lang="ts">
const route = useRoute()
const isProjects = computed(() => route.path.startsWith('/projects'))
</script>

<template>
  <header class="site-header">
    <NuxtLink class="brand" to="/" aria-label="메인 페이지로 이동">LEE EUNGJAE<span>.</span></NuxtLink>
    <nav aria-label="주요 메뉴">
      <NuxtLink v-if="!isProjects" to="/#experience">경력</NuxtLink>
      <NuxtLink to="/projects/" :aria-current="isProjects ? 'page' : undefined">프로젝트</NuxtLink>
      <NuxtLink v-if="!isProjects" to="/#skills">기술</NuxtLink>
      <a class="nav-cta" href="/assets/LeeEungJae_Resume.pdf" download>PDF 이력서</a>
    </nav>
  </header>
</template>

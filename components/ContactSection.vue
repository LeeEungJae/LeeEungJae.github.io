<script setup lang="ts">
withDefaults(defineProps<{ projectPage?: boolean }>(), { projectPage: false })
</script>

<template>
  <section class="contact section" :aria-labelledby="projectPage ? 'project-contact-title' : 'contact-title'">
    <p class="section-label">{{ projectPage ? 'NEXT' : 'CONTACT' }}</p>
    <h2 :id="projectPage ? 'project-contact-title' : 'contact-title'">
      <template v-if="projectPage">전체 경력은 PDF 이력서에서<br>한눈에 확인할 수 있습니다.</template>
      <template v-else>함께 만들 제품에 관해<br>이야기 나누고 싶습니다.</template>
    </h2>
    <div class="actions">
      <a class="button primary" :class="{ 'download-first': projectPage }" :href="projectPage ? '/assets/LeeEungJae_Resume.pdf' : 'mailto:god123564@naver.com'" :download="projectPage || undefined">
        {{ projectPage ? 'PDF 이력서' : '이메일 보내기' }} <span aria-hidden="true">{{ projectPage ? '↓' : '↗' }}</span>
      </a>
      <a v-if="!projectPage" class="button" href="https://github.com/LeeEungJae" target="_blank" rel="noopener noreferrer">GitHub</a>
      <a v-if="!projectPage" class="button" href="/assets/LeeEungJae_Resume.pdf" download>PDF 이력서 <span aria-hidden="true">↓</span></a>
      <a v-if="projectPage" class="button" href="mailto:god123564@naver.com">이메일 보내기</a>
      <NuxtLink v-if="projectPage" class="text-link" to="/">메인으로 돌아가기</NuxtLink>
    </div>
  </section>
</template>

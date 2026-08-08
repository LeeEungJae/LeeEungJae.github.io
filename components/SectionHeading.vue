<script setup lang="ts">
defineProps<{
  label: string
  title: string
  aside?: string
}>()
</script>

<template>
  <div class="section-heading">
    <div>
      <p class="section-label">{{ label }}</p>
      <h2>{{ title }}</h2>
    </div>
    <p v-if="aside" class="section-aside" v-html="aside" />
  </div>
</template>

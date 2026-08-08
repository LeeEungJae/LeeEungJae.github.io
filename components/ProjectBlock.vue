<script setup lang="ts">
defineProps<{ label: string; title: string }>()
</script>

<template>
  <section class="project-block">
    <p class="block-label">{{ label }}</p>
    <div>
      <h3>{{ title }}</h3>
      <slot />
    </div>
  </section>
</template>

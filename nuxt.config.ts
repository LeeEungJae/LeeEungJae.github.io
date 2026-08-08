export default defineNuxtConfig({
  compatibilityDate: '2026-08-08',
  devtools: { enabled: true },
  css: ['~/assets/css/main.css'],
  nitro: {
    preset: 'github_pages',
    prerender: {
      routes: ['/', '/projects/'],
    },
  },
  app: {
    head: {
      htmlAttrs: { lang: 'ko' },
      meta: [
        { name: 'theme-color', content: '#f4f1e9' },
        { property: 'og:type', content: 'website' },
      ],
      link: [
        { rel: 'icon', href: '/assets/favicon.svg', type: 'image/svg+xml' },
      ],
    },
  },
  typescript: {
    strict: true,
  },
})

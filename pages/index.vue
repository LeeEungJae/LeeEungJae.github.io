<script setup lang="ts">
import { capabilities, education, experiences, heroFacts, skills } from '~/data/portfolio'

useSeoMeta({
  title: '이응재 | Frontend Engineer',
  description: '스마일게이트 프론트엔드 개발자 이응재의 이력서와 프로젝트 포트폴리오',
  ogTitle: '이응재 | Frontend Engineer',
  ogDescription: '인증 플랫폼의 구조를 개선하고, 글로벌 협업의 흐름까지 책임지는 프론트엔드 개발자입니다.',
  ogUrl: 'https://leeeungjae.github.io/',
})
useHead({ link: [{ rel: 'canonical', href: 'https://leeeungjae.github.io/' }] })
</script>

<template>
  <main id="content">
    <section id="top" class="hero">
      <div class="hero-copy">
        <p class="eyebrow">FRONTEND ENGINEER · 2021 - PRESENT</p>
        <h1>프론트엔드 개발자<br><span>이응재입니다.</span></h1>
        <p class="lead">인증 플랫폼의 중복 구조를 Vue SPA로 통합하고, 글로벌 개발자들과 제품을 완성해 온 스마일게이트 프론트엔드 개발자 이응재입니다.</p>
        <div class="actions">
          <NuxtLink class="button primary" to="/projects/">프로젝트 살펴보기 <span aria-hidden="true">↗</span></NuxtLink>
          <a class="button" href="/assets/LeeEungJae_Resume.pdf" download>PDF 이력서 <span aria-hidden="true">↓</span></a>
          <a class="text-link" href="mailto:god123564@naver.com">god123564@naver.com</a>
        </div>
      </div>
      <aside class="hero-facts" aria-label="경력 요약">
        <div v-for="fact in heroFacts" :key="fact.label">
          <strong>{{ fact.value }}</strong>
          <span>{{ fact.label }}</span>
        </div>
      </aside>
    </section>

    <section class="statement section" aria-labelledby="statement-title">
      <p class="section-label">PROFILE</p>
      <h2 id="statement-title">화면을 만드는 데서 멈추지 않고,<br>제품이 오래 운영될 수 있는 구조를 만듭니다.</h2>
      <div class="statement-grid">
        <p>2021년부터 스마일게이트에서 프론트엔드 개발자 대리로 근무하고 있습니다. 약 3-4년간 공통 인증 서비스 Accounts의 프론트엔드 설계·개발·운영을 담당했고, 현재는 게임 창작자 플랫폼 Creator Hub를 개발하고 있습니다.</p>
        <p>기술적 문제뿐 아니라 일정과 요구사항의 위험을 먼저 발견하고 해결하는 것을 중요하게 생각합니다. 해외 개발자와 업무를 나누고 진행 상황을 확인하며, 필요할 때 직접 개발과 업무 재분배로 제품의 완성을 책임집니다.</p>
      </div>
    </section>

    <section id="experience" class="section" aria-labelledby="experience-title">
      <SectionHeading label="EXPERIENCE" title="경력" aside="Smilegate · Frontend Developer, Assistant Manager<br>2021 - Present" />
      <ExperienceCard v-for="experience in experiences" :key="experience.id" :experience="experience" />
    </section>

    <section class="section capabilities" aria-labelledby="capabilities-title">
      <p class="section-label">CAPABILITIES</p>
      <h2 id="capabilities-title">다양한 인증 환경을<br>하나의 경험으로 연결했습니다.</h2>
      <div class="capability-list">
        <div v-for="capability in capabilities" :key="capability.number">
          <span>{{ capability.number }}</span>
          <strong>{{ capability.title }}</strong>
          <p>{{ capability.description }}</p>
        </div>
      </div>
    </section>

    <section id="skills" class="section" aria-labelledby="skills-title">
      <SectionHeading label="SKILLS" title="기술" aside="실무에서 사용한 기술을 중심으로 정리했습니다." />
      <div class="skills-table">
        <div v-for="skill in skills" :key="skill.category">
          <span>{{ skill.category }}</span>
          <p>{{ skill.values }}</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="education-title">
      <p class="section-label">EDUCATION</p>
      <h2 id="education-title">교육</h2>
      <div class="education-list">
        <div v-for="item in education" :key="item.name">
          <div><strong>{{ item.name }}</strong><p>{{ item.description }}</p></div>
          <time :datetime="item.datetime">{{ item.period }}</time>
        </div>
      </div>
    </section>

    <ContactSection />
  </main>
</template>

<script setup lang="ts">
useSeoMeta({
  title: '프로젝트 | 이응재',
  description: '프론트엔드 개발자 이응재의 Creator Hub와 Accounts 프로젝트 사례',
  ogTitle: '프로젝트 | 이응재',
  ogDescription: '구조 개선과 글로벌 협업을 중심으로 정리한 프론트엔드 프로젝트 사례입니다.',
  ogUrl: 'https://leeeungjae.github.io/projects/',
})
useHead({ link: [{ rel: 'canonical', href: 'https://leeeungjae.github.io/projects/' }] })
</script>

<template>
  <main id="content" class="projects-main">
    <section class="projects-hero">
      <p class="eyebrow">SELECTED WORK · 2021 - PRESENT</p>
      <h1>문제를 발견하고,<br><span>구조와 실행으로 해결한 경험.</span></h1>
      <p class="lead">기능 목록보다 문제를 어떻게 정의하고 해결했는지, 그리고 제품과 팀에 어떤 변화를 만들었는지를 중심으로 정리했습니다.</p>
    </section>

    <article id="creator-hub" class="project-detail">
      <header class="project-intro">
        <div><p class="project-number">PROJECT 01 · CURRENT</p><h2>Creator Hub</h2><p class="project-subtitle">게임 창작자 센터 프론트엔드 개발과 글로벌 협업</p></div>
        <dl><div><dt>Role</dt><dd>Frontend Development<br>Work Coordination</dd></div><div><dt>Team</dt><dd>베트남 FE 2명과 공동 개발</dd></div><div><dt>Stack</dt><dd>Nuxt 3 · FSD<br>Tailwind CSS</dd></div></dl>
      </header>
      <ProjectBlock label="OVERVIEW" title="개발뿐 아니라 일정과 요구사항의 완성까지 책임졌습니다.">
        <p>재미버스 플랫폼에 입점하는 게임의 창작자를 위한 Creator Hub 프론트엔드를 담당했습니다. 팀 모노레포 안에서 주요 기능을 개발하고, 베트남 프론트엔드 개발자들과 업무를 나누어 공동 개발했습니다.</p>
      </ProjectBlock>
      <ProjectBlock label="DELIVERY" title="일정 위험을 발견하고 업무를 재구성했습니다.">
        <p>협업 과정에서 일부 개발 업무의 일정 지연 가능성을 확인했습니다. 해당 업무를 직접 보완하는 동시에 PL과 추가 인력 투입을 논의했고, 인력이 배정된 후에는 남은 업무를 다시 분배했습니다.</p>
        <p>개발 결과를 기획서와 비교해 누락된 요구사항을 확인하고 담당 개발자에게 전달했습니다. 개발과 조율을 병행해 전체 범위를 예정된 일정 안에 마무리했습니다.</p>
        <div class="result-callout"><span>RESULT</span><strong>일정 위험 조기 발견 → 직접 개발 및 추가 인력 협의 → 업무 재분배 → 예정 일정 준수</strong></div>
      </ProjectBlock>
      <ProjectBlock label="ARCHITECTURE" title="공통 도메인과 접근 제어를 일관된 구조로 만들었습니다.">
        <ul class="detail-list"><li><strong>FSD 엔티티</strong><span>사용자·게임 관련 Store, Composable, API Fetch 및 데이터 변환 로직을 공통화했습니다.</span></li><li><strong>2Depth LNB</strong><span>게임 선택 상태와 현재 경로를 기준으로 하위 메뉴와 페이지 진입 동선을 구성했습니다.</span></li><li><strong>접근 권한</strong><span>권한이 없거나 비정상적인 진입 상태를 공통으로 검증하고 적절한 오류 흐름으로 연결했습니다.</span></li></ul>
      </ProjectBlock>
      <ProjectBlock label="AUTOMATION" title="반복적인 QA 처리 흐름을 표준화했습니다.">
        <p>QA 티켓을 입력하면 관련 코드 탐색, 수정, 브랜치 생성, 팀 규칙에 맞는 커밋, Push, Merge Request 작성을 순서대로 수행하는 Claude Code 스킬을 제작했습니다. 자동화 결과를 개발자가 검토하는 흐름으로 구성해 반복 작업보다 변경 내용과 요구사항 검증에 집중할 수 있도록 했습니다.</p>
      </ProjectBlock>
    </article>

    <article id="accounts" class="project-detail">
      <header class="project-intro">
        <div><p class="project-number">PROJECT 02 · ABOUT 3-4 YEARS</p><h2>Accounts</h2><p class="project-subtitle">공통 인증 서비스의 Vue SPA 전환과 운영</p></div>
        <dl><div><dt>Role</dt><dd>Frontend Architecture<br>Development & Operation</dd></div><div><dt>Scope</dt><dd>Web · App · Launcher · SDK</dd></div><div><dt>Stack</dt><dd>Vue · SPA<br>WebView · CDN</dd></div></dl>
      </header>
      <ProjectBlock label="PROBLEM" title="같은 인증 기능이 목적과 환경마다 별도 페이지로 존재했습니다.">
        <p>기존 인증 서비스는 백엔드 프로젝트의 JSP 화면으로 구현되어 백엔드 팀이 프론트엔드까지 함께 관리하고 있었습니다. 같은 본인인증 기능도 클라이언트용, 모바일용, 회원가입용, 약관 해지용 등으로 나뉘었고 PC 웹과 모바일 웹도 별도 서비스로 운영되었습니다.</p>
        <p>유사한 화면과 로직이 여러 곳에 중복되면서 기능 수정 시 확인해야 할 관리 지점이 많았고, 프론트엔드와 백엔드의 책임 범위도 명확히 나뉘지 않았습니다.</p>
      </ProjectBlock>
      <ProjectBlock label="SOLUTION" title="Vue SPA로 분리하고 인증 UI와 로직을 공통화했습니다.">
        <p>프론트엔드 영역을 Vue SPA로 분리하고, 용도별로 반복되던 인증 화면과 로직을 공통 구조로 통합했습니다. PC·모바일과 서비스별 차이는 실행 환경 및 설정에 따라 처리하도록 구성했습니다.</p>
        <div class="before-after"><div><span>BEFORE</span><strong>JSP 결합 구조</strong><p>목적별 인증 페이지<br>PC·모바일 별도 서비스<br>분산된 관리 지점</p></div><div class="arrow" aria-hidden="true">→</div><div><span>AFTER</span><strong>Vue SPA</strong><p>공통 인증 UI·로직<br>환경·설정 기반 분기<br>직군별 책임 분리</p></div></div>
      </ProjectBlock>
      <ProjectBlock label="AUTHENTICATION" title="하나의 구조에서 다양한 인증 방식과 실행 환경을 지원했습니다.">
        <ul class="detail-list"><li><strong>서드파티 로그인</strong><span>Google, Facebook, Naver, X, Apple, Steam 로그인을 지원했습니다.</span></li><li><strong>확장 인증</strong><span>CAPTCHA, QR 코드 로그인, 앱 푸시 로그인 흐름을 구현했습니다.</span></li><li><strong>멀티 환경</strong><span>PC·모바일 웹, 런처, 앱 WebView, 모바일 SDK 환경과 연동했습니다.</span></li><li><strong>글로벌 정책</strong><span>국내외 서비스의 서로 다른 회원·인증 정책과 브랜드 요구사항을 반영했습니다.</span></li></ul>
      </ProjectBlock>
      <ProjectBlock label="RESULT" title="중복된 관리 범위를 줄이고 업무의 경계를 명확히 했습니다.">
        <p>공통 기능을 한곳에서 관리할 수 있게 만들고 프론트엔드의 개발·운영 영역을 백엔드에서 분리했습니다. 이를 통해 프론트엔드와 백엔드 개발자가 각자의 전문 영역에 집중할 수 있는 구조를 마련했습니다.</p>
      </ProjectBlock>
    </article>

    <ContactSection project-page />
  </main>
</template>

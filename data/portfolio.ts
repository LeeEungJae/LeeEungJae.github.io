export interface Impact {
  label: string
  description: string
}

export interface Experience {
  index: string
  id: string
  eyebrow: string[]
  title: string
  summary: string
  impacts: Impact[]
  featured?: boolean
}

export const heroFacts = [
  { value: '5+ years', label: 'Frontend Experience' },
  { value: '3-4 years', label: 'Accounts Ownership' },
  { value: 'Global', label: 'Web · App · Launcher · SDK' },
]

export const experiences: Experience[] = [
  {
    index: '01',
    id: 'creator-hub',
    eyebrow: ['CURRENT', 'Creator Hub', 'Frontend Development & Coordination'],
    title: '개발과 조율을 함께 맡아\n예정된 일정을 지켰습니다.',
    summary: '게임 창작자 센터의 주요 기능을 개발하고, 베트남 프론트엔드 개발자 2명과 기능을 나누어 공동 개발했습니다.',
    impacts: [
      { label: '상황', description: '일부 개발 업무에서 일정 지연 가능성이 발생' },
      { label: '대응', description: '업무 직접 보완, PL과 추가 인력 투입 논의, 업무 재분배' },
      { label: '결과', description: '개발 범위를 안정적으로 마무리하고 예정된 일정 준수' },
    ],
    featured: true,
  },
  {
    index: '02',
    id: 'accounts',
    eyebrow: ['Accounts', '약 3-4년', 'Frontend Ownership'],
    title: '흩어진 인증 화면을\n하나의 SPA 구조로 통합했습니다.',
    summary: '백엔드 JSP 프로젝트에 결합되어 있던 인증 화면을 Vue SPA로 분리했습니다. 목적별로 중복되던 본인인증 페이지와 별도로 운영되던 PC·모바일 웹을 공통 구조에서 관리하도록 개선했습니다.',
    impacts: [
      { label: '문제', description: '유사 페이지와 PC·모바일 서비스가 분리되어 관리 지점 증가' },
      { label: '개선', description: '공통 인증 UI·로직 통합, 환경과 설정에 따른 차이 처리' },
      { label: '결과', description: '중복 관리 범위 축소, 프론트엔드·백엔드 책임 분리' },
    ],
  },
]

export const capabilities = [
  { number: '01', title: 'Multi-platform', description: 'PC 웹, 모바일 웹, 앱 WebView, 런처, SDK 환경 대응' },
  { number: '02', title: 'Authentication', description: 'CAPTCHA, 서드파티 로그인, QR 로그인, 앱 푸시 로그인' },
  { number: '03', title: 'Global Service', description: '한국을 포함한 글로벌 서비스의 국가별 회원·인증 정책 대응' },
]

export const skills = [
  { category: 'Language', values: 'JavaScript · HTML · CSS' },
  { category: 'Frontend', values: 'Vue.js · Nuxt 3 · Tailwind CSS' },
  { category: 'Architecture', values: 'SPA · Feature-Sliced Design · Monorepo' },
  { category: 'Tooling', values: 'Vite · pnpm · Git · Claude Code' },
  { category: 'Collaboration', values: 'Global Collaboration · QA Coordination · Sprint Delivery' },
]

export const education = [
  { name: '삼성 청년 SW 아카데미', description: 'SSAFY · 웹 개발자 교육', period: '2019', datetime: '2019' },
  { name: '울산대학교', description: 'IT융합학부 학사', period: '2013 - 2019.02', datetime: '2019-02' },
]

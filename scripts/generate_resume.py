from pathlib import Path
from shutil import copyfile

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "LeeEungJae_Resume.pdf"
WEB_COPY = ROOT / "public" / "assets" / "LeeEungJae_Resume.pdf"

FONT_REGULAR = "/System/Library/Fonts/Supplemental/AppleGothic.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/AppleGothic.ttf"
pdfmetrics.registerFont(TTFont("ResumeKR", FONT_REGULAR))
pdfmetrics.registerFont(TTFont("ResumeKRBold", FONT_BOLD))

INK = colors.HexColor("#171714")
MUTED = colors.HexColor("#65645E")
LINE = colors.HexColor("#D8D3C8")
ACCENT = colors.HexColor("#E9472A")
PAPER = colors.HexColor("#FFFEFA")
SOFT = colors.HexColor("#F4F1E9")


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.line(18 * mm, 13 * mm, 192 * mm, 13 * mm)
    canvas.setFont("ResumeKR", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 8.5 * mm, "LEE EUNGJAE · FRONTEND ENGINEER")
    canvas.drawRightString(192 * mm, 8.5 * mm, f"{doc.page}")
    canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="NameKR", fontName="ResumeKRBold", fontSize=25, leading=30, textColor=INK, spaceAfter=2 * mm))
styles.add(ParagraphStyle(name="RoleKR", fontName="ResumeKR", fontSize=10.5, leading=15, textColor=ACCENT, spaceAfter=5 * mm))
styles.add(ParagraphStyle(name="ContactKR", fontName="ResumeKR", fontSize=8.5, leading=13, textColor=MUTED))
styles.add(ParagraphStyle(name="IntroKR", fontName="ResumeKR", fontSize=10.2, leading=17, textColor=INK))
styles.add(ParagraphStyle(name="SectionKR", fontName="ResumeKRBold", fontSize=9.5, leading=12, textColor=ACCENT, tracking=1.2, spaceBefore=5 * mm, spaceAfter=2.5 * mm))
styles.add(ParagraphStyle(name="JobKR", fontName="ResumeKRBold", fontSize=13, leading=17, textColor=INK))
styles.add(ParagraphStyle(name="DateKR", fontName="ResumeKR", fontSize=8.5, leading=12, textColor=MUTED, alignment=TA_RIGHT))
styles.add(ParagraphStyle(name="ProjectKR", fontName="ResumeKRBold", fontSize=10.5, leading=15, textColor=INK, spaceBefore=2 * mm, spaceAfter=1 * mm))
styles.add(ParagraphStyle(name="MetaKR", fontName="ResumeKR", fontSize=8, leading=12, textColor=MUTED, spaceAfter=1.5 * mm))
styles.add(ParagraphStyle(name="BodyKR", fontName="ResumeKR", fontSize=8.7, leading=14, textColor=INK, spaceAfter=1.4 * mm))
styles.add(ParagraphStyle(name="BulletKR", fontName="ResumeKR", fontSize=8.5, leading=13.5, leftIndent=3.5 * mm, firstLineIndent=-3.5 * mm, textColor=INK, bulletIndent=0, spaceAfter=1 * mm))
styles.add(ParagraphStyle(name="SkillLabelKR", fontName="ResumeKRBold", fontSize=8.5, leading=13, textColor=INK))
styles.add(ParagraphStyle(name="SkillKR", fontName="ResumeKR", fontSize=8.5, leading=13, textColor=MUTED))


def section(title):
    return [Paragraph(title, styles["SectionKR"]), HRFlowable(width="100%", thickness=0.7, color=INK, spaceAfter=3 * mm)]


def bullet(text):
    return Paragraph(f"•&nbsp;&nbsp;{text}", styles["BulletKR"])


def role_header(title, date, subtitle=None):
    cells = [[Paragraph(title, styles["JobKR"]), Paragraph(date, styles["DateKR"])]]
    table = Table(cells, colWidths=[130 * mm, 44 * mm], hAlign="LEFT")
    table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    result = [table]
    if subtitle:
        result.append(Paragraph(subtitle, styles["MetaKR"]))
    return result


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    WEB_COPY.parent.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=18 * mm,
        title="이응재 프론트엔드 개발자 이력서",
        author="이응재",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="resume")
    doc.addPageTemplates(PageTemplate(id="resume-page", frames=[frame], onPage=footer))

    story = []
    header = Table(
        [[Paragraph("이응재", styles["NameKR"]), Paragraph("god123564@naver.com<br/>github.com/LeeEungJae<br/>leeeungjae.github.io", styles["ContactKR"])]],
        colWidths=[117 * mm, 57 * mm],
    )
    header.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("ALIGN", (1, 0), (1, 0), "RIGHT"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    story.extend([header, Paragraph("FRONTEND ENGINEER · ASSISTANT MANAGER", styles["RoleKR"]), HRFlowable(width="100%", thickness=2, color=ACCENT, spaceAfter=5 * mm)])
    story.append(Paragraph("인증 플랫폼의 중복 구조를 Vue SPA로 통합하고, 글로벌 개발자들과 제품을 완성해 온 프론트엔드 개발자입니다. 화면 구현에 머무르지 않고 운영 가능한 구조, 명확한 역할 분리, 안정적인 일정까지 함께 고민합니다.", styles["IntroKR"]))

    story.extend(section("EXPERIENCE"))
    story.extend(role_header("스마일게이트 · 프론트엔드 개발자 대리", "2021 - 현재", "공통 인증 서비스 Accounts 약 3-4년 담당 · 이후 Creator Hub 개발 중"))

    creator = [
        Paragraph("Creator Hub · 게임 창작자 센터", styles["ProjectKR"]),
        Paragraph("Nuxt 3 · FSD · Tailwind CSS · Monorepo", styles["MetaKR"]),
        bullet("사용자·게임 엔티티, Store, Composable, API 데이터 변환 로직을 공통화하고 2Depth LNB 및 접근 권한 검증 흐름을 구현했습니다."),
        bullet("베트남 프론트엔드 개발자 2명과 기능을 나누고, 작업 티켓 분배·일정 확인·요구사항 검증·QA 이슈 관리를 담당했습니다."),
        bullet("일부 업무의 일정 지연 가능성을 조기에 확인해 직접 개발을 보완하고, PL과 추가 인력 투입을 논의한 뒤 업무를 재분배해 예정된 일정을 지켰습니다."),
        bullet("QA 티켓의 코드 탐색부터 브랜치·커밋·Push·Merge Request 작성까지 표준화하는 Claude Code 스킬을 제작했습니다."),
    ]
    story.append(KeepTogether(creator))
    story.append(Spacer(1, 2.5 * mm))

    accounts = [
        Paragraph("Accounts · 공통 인증 서비스", styles["ProjectKR"]),
        Paragraph("Vue · SPA · WebView · CDN · Global Service", styles["MetaKR"]),
        bullet("백엔드 JSP 프로젝트에 결합되어 있던 인증 화면을 Vue SPA로 분리하고 프론트엔드 설계·개발·운영을 담당했습니다."),
        bullet("클라이언트·모바일·회원가입·약관 해지 등 목적별로 중복된 본인인증 페이지와 별도 운영되던 PC·모바일 웹을 공통 구조로 통합했습니다."),
        bullet("실행 환경과 설정에 따라 서비스별 화면·정책 차이를 처리해 중복 관리 범위를 줄이고 프론트엔드·백엔드의 책임을 분리했습니다."),
        bullet("CAPTCHA, Google·Facebook·Naver·X·Apple·Steam 로그인, QR 코드 로그인, 앱 푸시 로그인을 지원했습니다."),
        bullet("웹·앱 WebView·런처·모바일 SDK 환경과 국내외 서비스의 서로 다른 회원·인증 정책에 대응했습니다."),
    ]
    story.append(KeepTogether(accounts))

    story.append(PageBreak())
    story.extend(section("SELECTED PROBLEM SOLVING"))
    story.extend(role_header("01 · JSP 인증 화면의 Vue SPA 전환", "Accounts"))
    story.append(Paragraph("같은 본인인증 기능이 사용 목적마다 별도 페이지로 존재하고 PC·모바일 웹도 따로 운영되어 관리 지점이 많았습니다. 공통 인증 UI와 로직을 Vue SPA로 통합하고, 환경·설정에 따라 차이를 처리하도록 설계했습니다. 그 결과 반복되는 관리 범위를 줄이고 프론트엔드와 백엔드가 각자의 전문 영역에 집중할 수 있는 구조를 만들었습니다.", styles["BodyKR"]))
    story.append(Spacer(1, 4 * mm))
    story.extend(role_header("02 · 글로벌 협업의 일정 위험 대응", "Creator Hub"))
    story.append(Paragraph("해외 개발자와의 공동 개발 중 일부 업무의 지연 가능성을 확인했습니다. 해당 기능을 직접 보완하면서 추가 인력 투입을 논의하고, 인력 배정 후 업무를 다시 분배했습니다. 개발 결과와 누락 요구사항까지 확인해 계획된 범위를 예정된 일정 안에 마무리했습니다.", styles["BodyKR"]))

    story.extend(section("SKILLS"))
    skill_rows = [
        [Paragraph("Language", styles["SkillLabelKR"]), Paragraph("JavaScript · HTML · CSS", styles["SkillKR"])],
        [Paragraph("Frontend", styles["SkillLabelKR"]), Paragraph("Vue.js · Nuxt 3 · Tailwind CSS", styles["SkillKR"])],
        [Paragraph("Architecture", styles["SkillLabelKR"]), Paragraph("SPA · Feature-Sliced Design · Monorepo", styles["SkillKR"])],
        [Paragraph("Tooling", styles["SkillLabelKR"]), Paragraph("Vite · pnpm · Git · Claude Code", styles["SkillKR"])],
        [Paragraph("Domain", styles["SkillLabelKR"]), Paragraph("Authentication · WebView · Global Service · QA Coordination", styles["SkillKR"])],
    ]
    skill_table = Table(skill_rows, colWidths=[38 * mm, 136 * mm])
    skill_table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 3.2 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2 * mm)]))
    story.append(skill_table)

    story.extend(section("EDUCATION"))
    education = Table(
        [
            [Paragraph("삼성 청년 SW 아카데미", styles["SkillLabelKR"]), Paragraph("SSAFY · 웹 개발자 교육", styles["SkillKR"]), Paragraph("2019", styles["DateKR"])],
            [Paragraph("울산대학교", styles["SkillLabelKR"]), Paragraph("IT융합학부 학사", styles["SkillKR"]), Paragraph("2013 - 2019.02", styles["DateKR"])],
        ],
        colWidths=[55 * mm, 76 * mm, 43 * mm],
    )
    education.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 3 * mm), ("BOTTOMPADDING", (0, 0), (-1, -1), 3 * mm)]))
    story.append(education)

    story.extend(section("CONTACT"))
    story.append(Paragraph("Email&nbsp;&nbsp; god123564@naver.com&nbsp;&nbsp;&nbsp;&nbsp; GitHub&nbsp;&nbsp; github.com/LeeEungJae&nbsp;&nbsp;&nbsp;&nbsp; Portfolio&nbsp;&nbsp; leeeungjae.github.io", styles["BodyKR"]))

    doc.build(story)
    copyfile(OUTPUT, WEB_COPY)


if __name__ == "__main__":
    build()

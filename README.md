# koreport-depart

제조회사 부서별 반복 업무를 맡는 Agent Skill 20개입니다. 같은 부서가 다음 달, 다른 차종, 다른 파일 형식으로 올려도 같은 규칙으로 계산·판정하고 보고 문장·메일 초안까지 만듭니다. 보고 문장은 [koreport-revise](https://github.com/iksangyoo-sys/koreport-revise)의 문장 기준, 장표는 [koreport-skill](https://github.com/iksangyoo-sys/koreport-skill)의 회사 양식을 따릅니다.

## 스킬 목록

| No | 부서 | 스킬 | 맡는 일 | 작동 문구 예 |
|---|---|---|---|---|
| 01 | 기획 | `depart-planning-onepage` | 회의 PPT → 결정용 세로 A4 원페이지 | 회의자료 요약해 줘, 원페이지로 정리해 줘 |
| 02 | 자재 | `depart-material-requirement` | 생산계획·BOM·재고 → 부족량·발주량·마감일 | 자재 소요량 뽑아 줘, 부족한 자재 찾아 줘 |
| 03 | 재고 | `depart-inventory-grade` | 품번 재고 → 장부 확인·등급·처리 제안 | 재고 진단해 줘, 악성재고 찾아 줘 |
| 04 | 물류 | `depart-logistics-shipping` | 납품 요청(메일·표) → 출하지시·배분 | 납품요청 정리해 줘, 출하지시서 만들어 줘 |
| 05 | 무역 | `depart-trade-docs-check` | PO·CI·PL 대조 → NG·금액 영향·재발행 요청 | 선적서류 검증해 줘, PO CI PL 대조해 줘 |
| 06 | 영업 | `depart-sales-weekly` | 주간 출하 → 증산·감산 판정·회의 장표 | 주간 출하 분석해 줘, 증산할 품번 뽑아 줘 |
| 07 | 소싱 | `depart-sourcing-quote` | 조건 다른 견적 → 도착단가·순위·재협상 메일 | 견적 비교해 줘, 도착단가로 견적 맞춰 줘 |
| 08 | 품질 | `depart-quality-audit` | 공정감사 → 협력사별 개선요청서 | 개선요청서 만들어 줘, 심사 결과 회신문 써 줘 |
| 09 | 인사 | `depart-hr-interview` | 면접 메모 → 평가 취합·2차 추천 | 면접 평가 정리해 줘, 면접 메모 취합해 줘 |
| 10 | 재무 | `depart-finance-card` | 카드 내역 × 경비규정 → 소명 대상 | 법인카드 점검해 줘, 경비 규정 위반 찾아 줘 |
| 11 | 안전 | `depart-safety-risk` | 위험성평가·점검 지적 → 개선조치 대장·작업중지 검토 | 위험성평가 정리해 줘, 안전점검 미조치 뽑아 줘 |
| 12 | 환경 | `depart-env-discharge` | 수질·대기 측정·폐기물 → 기준 초과·근접·추이 | 배출기준 초과 확인해 줘, 이번 달 환경 실적 뽑아 줘 |
| 13 | 생산 | `depart-production-daily` | 운전일지 → 생산 차이·수율·운전 이탈·교대 인계서 | 생산일보 정리해 줘, 교대 인계서 만들어 줘 |
| 14 | 품질(분석) | `depart-lab-analysis` | 분석 결과 → 신뢰성·합부·관리도 신호·재분석 | 분석 결과 판정해 줘, 관리도 이상 찾아 줘 |
| 15 | 품질(관리) | `depart-quality-8d` | 클레임·품질 이슈 → 8D 초안·봉쇄 수량·고객 회신 | 8D 써 줘, 고객 클레임 대응 보고서 만들어 줘 |
| 16 | 기계정비 | `depart-maint-history` | 고장·정비 이력 → MTBF·MTTR·반복 고장·정비 순위 | 설비 고장 이력 분석해 줘, 예방정비 계획 세워 줘 |
| 17 | 전기정비 | `depart-elec-inspection` | 절연·계기·백업 대장 → 기준 미달·추이·기한 경과 | 절연저항 추이 봐 줘, PLC 백업 누락 확인해 줘 |
| 18 | 행정·비서 | `depart-admin-schedule` | 일정 요청 → 주간 일정표·겹침·회신·브리핑 | 다음 주 일정 정리해 줘, 일정 겹치는 거 찾아 줘 |
| 19 | 마케팅 | `depart-marketing-receivable` | 계약 × 출하·청구·입금 → 이행률·미수 연령·마감 보고 | 계약 이행 현황 정리해 줘, 미수금 연체 뽑아 줘 |
| 20 | 보안IT | `depart-it-access-review` | 인사 명단 × 계정·권한 → 회수·확인 대상 | 계정 권한 점검해 줘, 퇴사자 계정 남은 거 찾아 줘 |

## 설치

**Claude Code·Codex·Cursor 등 (20개 한 번에)**

```bash
npx skills add iksangyoo-sys/koreport-depart
```

일부만 고르려면 설치 중 목록에서 선택합니다.

**Claude Code 플러그인으로**

```
/plugin marketplace add iksangyoo-sys/koreport-depart
/plugin install koreport-depart@koreport-depart
```

**claude.ai · Codex (같은 zip, 20개 한 번에)**

GitHub에서 Code → Download ZIP으로 받은 `koreport-depart-main.zip`을 각 앱의 플러그인 업로드에 올립니다.

- claude.ai는 `.claude-plugin/plugin.json`을 읽습니다.
- Codex는 `.codex-plugin/plugin.json`과 `skills/`를 읽습니다.

저장소에는 스킬 zip을 넣지 않습니다. zip 안에 또 zip이 있으면 업로드가 `Zip cannot contain nested zip files`로 거절됩니다.

**Gemini CLI**

Gemini CLI는 zip 업로드가 아니라 확장 폴더를 설치합니다. 받은 zip을 풀고, `gemini-extension.json`이 있는 폴더를 지정합니다.

```bash
gemini extensions install "C:\경로\koreport-depart-main"
```

GitHub에서 바로 설치할 수도 있습니다.

```bash
gemini extensions install https://github.com/iksangyoo-sys/koreport-depart
```

스킬은 `skills/*/SKILL.md`에서 자동으로 읽습니다.

**스킬 하나만**

저장소를 받은 뒤 `python scripts/build.py`를 실행하면 로컬 `zips/depart-*.zip`이 생깁니다. 그 중 파일 하나만 스킬로 업로드합니다. 만든 zip은 커밋하지 않습니다.

함께 설치하면 좋은 스킬: koreport-revise(보고 문장 기준), koreport-skill(회사 양식 장표, 01·06에서 사용). 없으면 부서 스킬이 공통 규칙 5·8·9를 직접 지킵니다.

## 쓰는 법

부서 파일(엑셀·PPT·메일 텍스트)을 올리고 작동 문구로 요청합니다. 스킬 이름을 부르지 않아도 됩니다. 결과 끝에는 항상 **확인 필요** 목록이 붙습니다. 자료에 없는 숫자·이름·날짜는 만들지 않습니다.

## 구성

```
shared/common-rules.md      공통 규칙 1~13 (원본, 여기만 고친다)
skills/<스킬>/SKILL.md       부서별 매개변수·계산·산출물
skills/<스킬>/references/common-rules.md   build.py가 복사한 사본
scripts/build.py            사본 복사 + 점검 + 로컬 zips/ 생성 (--check: 점검만)
zips/                       로컬 전용. 스킬 하나만 올릴 때 쓰고, 저장소에는 올리지 않음
.claude-plugin/plugin.json  claude.ai 플러그인 매니페스트
.codex-plugin/plugin.json   Codex 플러그인 매니페스트
gemini-extension.json       Gemini CLI 확장 매니페스트
.claude-plugin/             Claude Code 플러그인·마켓플레이스 정의
```

규칙을 바꿀 때: 공통 규칙은 `shared/common-rules.md`, 부서 기준(한도·주수·가중치·기한)은 각 SKILL.md 맨 앞 **매개변수** 표만 고친 뒤 `python scripts/build.py`를 실행하고 커밋합니다. 실습 파일의 품번·업체·사람·금액은 스킬에 넣지 않습니다(build.py가 실습 파일명 흔적을 막습니다).

## 바뀐 점

- 1.3.0 (2026-12-25): koreport-skill·goreport-skill의 검증 보강(수치 역검증, 점검 미실행을 통과로 쓰지 않기)을 업무 스킬에 맞게 옮겼다.
  공통 규칙 13(행 보존·숫자 되짚기·미실시 표기·치명 오류 6가지)을 추가하고, 11에 산식·기준이 바뀌면 밝히는 줄을 더했다.
  보고서 교정용 수치 대조기와 100점 평가표는 계산·판정 업무와 맞지 않아 넣지 않았다.

- 1.2.0 (2026-12-16): 이차전지 소재 제조회사 직무정의서 14개 직무를 기준으로, 기존 10개가 맡지 않던 부문 스킬 10개(11~20)를 추가했다.
  안전·환경·생산·품질(분석)·품질(관리)·기계정비·전기정비·행정비서·마케팅·보안IT. 각 스킬은 직무정의서의 업무 산출물(개선조치 관리대장, 방류수질 기준 비교표, 생산일보, 분석 결과, 8D, 설비이력카드, 프로그램 백업, 경영진 일정표, 월 매출 마감, 권한 매트릭스)을 결과물로 삼는다.
  일반 방법론(관리도 판정 규칙, MTBF·MTTR·가용도, 8D 단계, 접근권한 정기 점검 항목)은 skills.sh의 공개 스킬(asgard-ai-platform/skills `algo-mfg-spc` MIT, kishorkukreja/awesome-supply-chain `maintenance-planning` MIT, bagelhole/devops-security-agent-skills `access-review` MIT 등)을 참고해 공통 규칙에 맞춰 새로 썼다. 원문은 옮기지 않았다.

- 1.1.0 (2026-12-16): 정부 부처 전략목표 성과분석 보고서(일반화해 반영, 원문 미수록)의 지표 쓰는 법과 점검 관점을 반영했다.
  공통 규칙 11(지표 정의·좋은 방향·추이·목표 근거·내부/외부 원인·조치+시기), 12(개인정보·협력사 정보·기술자료 요구 제한)를 추가했다.
  부서별로 공급 집중(자재·소싱), 과잉 재고·자사 사유(재고), 적재 한도·요청일 차이(물류), 인도조건·원산지(무역),
  연속 미달(영업), 가격 연동 조건(소싱), 안전 즉시조치·반복 지적(품질), 직무 무관 정보·이해관계(인사),
  중복 승인·출장비 중복·대상 미기재·반복(재무), 추이 열·선택지별 영향(기획)을 더했다.

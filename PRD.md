# PRD: Tracking My World

## 1. Project Overview
* **프로젝트명:** Tracking my world (TMW)
* **비전:** 사용자의 디지털 파편(유튜브 시청 기록, 인스타그램 활동, 스크린타임)을 분석하여 '나의 주의력이 어디에 소비되고 있는지'를 시각화하고, 삶의 주도권을 되찾도록 돕는 도구.
* **철학:** 단순한 시간 기록을 넘어 '시청의 질(Quality of Consumption)'과 '몰입도'를 측정한다.

## 2. Global Development Rules (AI Instructions)
* **Clarification First:** 모든 작업 실행 전, 요구사항이 모호하거나 질문이 있다면 반드시 사용자에게 먼저 질문하고 확인받은 뒤 진행할 것.
* **Simple & Clear:** 코드는 복잡해서는 안 되며, 가독성이 높고 유지보수가 쉬운 간단명료한 구조를 지향할 것.
* **Privacy First:** 사용자의 시청 기록 등 민감한 데이터를 다루므로, 가급적 로컬 환경에서 처리하는 것을 원칙으로 함.

## 3. Product Roadmap
### Phase 1: Streamlit MVP (Current Focus)
* **목표:** 최소 기능 제품(MVP) 구현 및 데이터 분석 로직 검증.
* **방식:** Google Takeout(JSON) 등 사용자가 직접 다운로드한 데이터를 업로드하는 반자동 방식.
* **기술 스택:** Python, Streamlit, Pandas, Plotly.

### Phase 2: Professional Web Dashboard
* **목표:** UI/UX 고도화 및 데이터 영속성 확보.
* **기술 스택:** Next.js, React, Tailwind CSS, SQLite/PostgreSQL.

### Phase 3: Mobile App & Automation
* **목표:** 데이터 수집의 번거로움 해결 및 실시간 트래킹.
* **기술 스택:** React Native 또는 Flutter.
* **기능:** 브라우저 확장 프로그램 또는 OS API를 활용한 데이터 자동 동기화.

## 4. Key Features & Metrics (Phase 1)
### 4.1. 데이터 수집 (Data Ingestion)
* YouTube: `watch-history.json` 파일 파싱.
* Instagram: 활동 기록 데이터 파일 파싱.
* YouTube API 연동: 영상의 실제 길이(Duration)와 카테고리 정보 확보.

### 4.2. 분석 지표 (Metrics)
* **평균 시청 지속율 (Mean Retention Rate):** (실제 시청 시간 / 영상 전체 길이)를 통해 '진짜 몰입해서 본 영상' 선별.
* **도파민 노출도 (Dopamine Index):** 1분 미만 숏폼(Shorts/Reels) 시청 빈도 및 전환 속도 분석.
* **카테고리별 집중도:** 생산적 카테고리(교육, 자기계발 등) vs 엔터테인먼트 소비 비중 비교.

### 4.3. 대시보드 구성
* 사용자 데이터 업로드 섹션.
* 주간/일간 집중도 추이 차트.
* 주의력 소비 카테고리 분포도.

## 5. User Experience
* 사용자가 자신의 데이터를 업로드했을 때, 즉각적으로 "어제보다 주의력이 15% 개선되었습니다"와 같은 가치 있는 인사이트를 제공하여 데이터 업로드의 번거로움을 보상함.
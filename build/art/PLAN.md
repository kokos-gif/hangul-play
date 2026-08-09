# 미술 놀이 설계 근거와 작품 출처

대상은 만 6~7세이며, 정답 암기보다 **천천히 보기 → 눈에 보이는 근거 찾기 → 짧은 어린이용 설명 → 비교와 선택 이유 말하기**를 반복한다.
앱은 실제 그림 그리기, 박물관 방문, 어른·친구와의 대화를 보충하는 감상 도구이며 미술 성취기준 달성이나 다른 교과로의 전이를 보장하지 않는다.

## 미국 시각예술 표준 연결

미국 National Core Arts Standards의 유치원~1학년 Visual Arts / Responding을 중심으로 연결했다.

- `VA:Re7.2.K.a` 이미지가 무엇을 나타내는지 설명한다.
- `VA:Re7.2.1.a` 같은 소재를 나타낸 이미지를 비교한다.
- `VA:Re8.1.K.a` 소재와 관련 세부를 찾아 작품을 해석한다.
- `VA:Re8.1.1.a` 소재를 분류하고 형태의 특징을 찾는다.
- `VA:Re9.1.K.a` 좋아하는 작품을 고른 이유를 설명한다.
- `VA:Re9.1.1.a` 서로 다른 선호 이유로 작품을 나눈다.

원문: https://www.nationalartsstandards.org/customize-handbook?discipline=Visual+Arts

## 연구를 설계에 반영한 방법

1. Lopatovska & Hatoum (2016), *Not just a pretty picture: visual literacy education through art for young children*.
   뉴욕 지역 4~6세 17명을 대상으로 한 반구조화 면담에서 아이들은 색·모양·선 같은 단순 시각 요소를 이미 많이 알았고,
   짧은 교수 뒤 시각 요소 지식이 향상됐다. 표본이 작고 두 사립학교에 한정된 질적 연구라는 제한이 있다.
   https://doi.org/10.1108/JD-02-2016-0017

2. Lye, Garces-Bacsal, & Wright (2017), *Young Children’s Responses to Artworks: The Eye, the Mind, and the Body*.
   5~6세 15명이 다섯 차례 작품 감상에서 VTS 질문에 답한 질적 연구다. 아이들은 작품 내용·형식 요소·개인 경험·상상·감정을 말했고,
   개인 경험 연결이 전체 반응의 약 3분의 2였다. 앱의 관찰 질문과 생활 연결 설명에 반영했다.
   https://files.eric.ed.gov/fulltext/EJ1153638.pdf

3. Walker et al. (2024), *Age-adapted painting descriptions change the viewing behavior of young visitors to the Rijksmuseum*.
   이동식 시선추적에서 어린이 눈높이 설명은 설명에서 짚은 부분을 더 오래 보게 했고, 성인용 설명은 정보가 없는 조건과 뚜렷이 다르지 않았다.
   따라서 긴 미술사 강의 대신 한 장면·한 단서를 짚는 짧은 한국어 설명을 사용했다.
   https://doi.org/10.1038/s41598-024-73963-y

4. Bowen, Greene, & Kisida (2014), *Learning to Think Critically: A Visual Art Experiment*.
   미국 학생 3,811명(3~12학년)의 박물관 방문 무작위 실험에서 탐구식 관람 집단이 낯선 작품을 분석할 때 더 많은 비판적 사고 전략을 사용했다.
   대상 연령이 이 앱보다 높으므로 6~7세 효과로 일반화하지 않고, 관찰 근거를 말하는 활동 구조만 참고했다.
   https://doi.org/10.3102/0013189X13512675

## 10개 영역

| 영역 | 핵심 활동 | 표준 연결 |
|---|---|---|
| 명화 탐정 | 5초 조용히 보고 세부 기억 | Re8.1.K |
| 색깔 연구소 | 주조색·대비·따뜻함과 차가움 | Re8.1.1 |
| 선을 따라가요 | 곡선·직선·방향과 움직임 | Re8.1.1 |
| 모양 수집가 | 기본 모양과 반복 | Re8.1.1 |
| 가까이 멀리 | 크기·겹침·비스듬한 선·시점 | Re7.2.K |
| 빛과 날씨 | 그림자·반사·밝고 어두움 | Re8.1.K |
| 몸짓 속 이야기 | 행동·표정·장소를 근거로 읽기 | Re7.2.K |
| 화가의 손길 | 점묘·목판·붓자국·윤곽·무늬 | Re8.1.1 |
| 그림 둘 비교 | 소재·공간·기법 비교 | Re7.2.1 |
| 꼬마 큐레이터 | 선호 선택과 눈에 보이는 이유 말하기 | Re9.1.K/1 |

## 작품과 저작권

작품 메타데이터는 Art Institute of Chicago 공식 API에서 `is_public_domain=true`를 다시 확인한다.
이미지는 동일 작품의 Wikimedia Commons 파일 레코드가 Public Domain 또는 CC0임을 한 번 더 검사한 뒤 한 장씩 받는다.
완성 앱에는 각 작품의 한국어 제목·작가·연도와 소장처·퍼블릭 도메인·이미지 경로를 표시한다.
공식 공개 정책: https://www.artic.edu/open-access/open-access-images
API 문서: https://api.artic.edu/docs/

| key | 작품 | 작가 | AIC ID |
|---|---|---|---:|
| wave | 가나가와 앞바다의 큰 파도 | 가쓰시카 호쿠사이 | 24645 |
| bedroom | 침실 | 빈센트 반 고흐 | 28560 |
| sunday | 그랑드 자트 섬의 일요일 오후 | 조르주 쇠라 | 27992 |
| lilies | 수련 | 클로드 모네 | 16568 |
| bath | 아이 목욕 | 메리 카사트 | 111442 |
| apples | 사과 바구니 | 폴 세잔 | 111436 |
| paris | 비 오는 파리 거리 | 귀스타브 카유보트 | 20684 |
| sisters | 두 자매 | 피에르 오귀스트 르누아르 | 14655 |
| wheat | 밀 더미, 여름의 끝 | 클로드 모네 | 64818 |
| portrait | 자화상 | 빈센트 반 고흐 | 80607 |
| acrobats | 페르난도 서커스의 곡예사들 | 피에르 오귀스트 르누아르 | 81558 |
| garden | 시인의 정원 | 빈센트 반 고흐 | 14586 |

## 재현 순서

```powershell
python build/art/fetch_art.py
python build/art/tts_art.py
$env:STRICT_VOICE='1'
python build/art/build_art.py
```

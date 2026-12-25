# 다양성, 검증, 집중: 인류 발전의 병목에 관한 문헌 종합과 최소 배분 모형

**Diversity, Verification, Concentration: A Literature Synthesis and a Minimal Allocation Model of the Bottlenecks to Human Progress**

오현근 (Hyeon-Geun Oh) · 청주대학교 지적학과 · [ORCID 0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)

작업 논문 v0.1 · 2026-12-25 · 동료평가를 거치지 않음

## 초록

인류의 발전을 앞당기려면 보편성, 현실 개선, 다양성, 인지자원, 자본 집중 가운데 무엇을 택해야 하는가? 이 글은 다섯 가지가 경쟁하는 답이 아니라 탐색, 검증, 집중, 확산, 참여로 이어지는 한 과정의 서로 다른 단계라고 주장한다. 경험 연구는 이 주장을 부분적으로 지지한다. 연결을 제한한 집단이 더 복잡한 해법에 도달한 실험이 있지만 반대 결과도 있고, 연구비 집중의 수익은 대체로 체감하며, 발명가가 될 기회는 부모의 소득에 따라 크게 갈린다. 이어서 집중과 분산을 비교하는 최소 모형을 제시한다. 상위 비율 $q$에 자원을 몰아주는 것이 고른 분배보다 나으려면 규모수익 $\beta$가 임계값 $\beta^*=1-\ln G/\ln(1/q)$을 넘어야 하며, 선별 이득 $G$는 평가의 정확도에 달려 있다. 따라서 검증 능력은 집중을 정당화하는 조건이다. 두 번째 모의실험에서는 검증 노력이 고정된 채 후보만 늘어나면 채택된 결과물의 평균 품질이 오르다가 떨어진다. 생성형 AI로 생산 비용이 낮아진 시기에 개인이 할 수 있는 가장 희소한 기여는 산출량보다 검증일 수 있다.

**주제어:** 진보, 탐색과 활용, 연구비 배분, 집단지성, 재현성, 인공지능

## Abstract

Should efforts to accelerate human progress favour universality, practical improvement, diversity, cognitive resources or concentrated capital? We argue that these are stages of one process (exploration, verification, concentration, diffusion, participation) and not rival answers. The evidence supports this only in part: one experiment finds that partially connected groups reach more complex solutions, another finds the opposite for efficient networks; returns to concentrated research funding mostly diminish; and the chance of becoming an inventor varies steeply with parental income. We then give a minimal allocation model. Concentrating resources on a top fraction $q$ beats even dispersal only if returns to scale $\beta$ exceed $\beta^*=1-\ln G/\ln(1/q)$, where the selection gain $G$ depends on evaluation accuracy. Verification is therefore a precondition for concentration. In a second simulation, raising the number of candidates while total verification effort stays fixed first raises and then lowers the mean quality of what is accepted. As generative AI cheapens production, verification may be the scarcest contribution an individual can make.

## 1. 문제 제기

"인류를 발전시키려면 무엇을 해야 하는가"라는 물음은 흔히 하나를 고르는 문제로 제시된다. 보편타당한 원리를 따를 것인가, 눈앞의 현실을 고칠 것인가, 다양성을 지킬 것인가, 인지자원을 늘릴 것인가, 자본을 한곳에 몰아줄 것인가. 이 글은 이 물음을 병목의 문제로 바꾼다. 다섯 가지가 한 과정의 단계라면, 가장 가치 있는 투자는 그때 가장 막혀 있는 단계에 대한 투자이다.

발전 속도를 걱정할 근거는 있다. 미국 경제 전체에서 1930년대 이후 연구 노력은 약 23배로 늘었지만 연구 생산성은 약 41분의 1로 떨어졌고, 성장률을 유지하려면 약 13년마다 연구 노력을 두 배로 늘려야 한다는 추정이 있다 ([Bloom et al. 2020](https://doi.org/10.1257/aer.20180338)). 논문과 특허가 기존 흐름을 덜 바꾸게 되었다는 보고도 있다 ([Park et al. 2023](https://doi.org/10.1038/s41586-022-05543-x) (전문 미확인)). 다만 뒤의 결과는 논쟁 중이다. 참고문헌이 0건으로 기록된 자료 오류가 하락을 만들었다는 비판 ([Holst et al. 2024](https://doi.org/10.48550/arXiv.2402.14583), 프리프린트 (전문 미확인))과, 그 기준을 적용해도 하락이 남는다는 원저자의 반론 ([Park et al. 2025](https://doi.org/10.48550/arXiv.2503.00184), 프리프린트 (전문 미확인))이 맞서 있다.

### 1.1 용어와 가치 전제

이 글에서 **발전**은 사람들이 가치 있게 여기는 삶을 살 능력이 넓어지고, 그 능력이 다음 세대로 이어지는 것을 뜻한다. 이는 증명할 명제가 아니라 규범적 전제이다. 소득, 수명, 자유, 고통의 감소가 충돌할 때의 우선순위는 이 글의 분석으로 정할 수 없다.

**보편성**은 결론의 통일이 아니라 절차의 공유로 이해한다. 누구나 반박할 수 있고, 증거로 검증하며, 틀리면 고친다는 규칙이 여기에 속한다.

### 1.2 문헌의 범위

이 글은 체계적 문헌고찰이 아니라 주장별로 대표 연구와 반대 연구를 찾은 서술적 종합이다. 초록이나 서지 요약만 확인한 문헌에는 "(전문 미확인)"을 붙였다.

## 2. 다섯 단계와 증거

### 2.1 탐색: 다양성은 조건부로 유리하다

혁신은 소수 천재의 산물이라기보다 사회적 연결, 전달의 정확도, 문화적 변이에서 나오는 집단적 성질이라는 견해가 있다 ([Muthukrishna & Henrich 2016](https://doi.org/10.1098/rstb.2015.0192) (전문 미확인)). 그러나 인구가 많을수록 문화가 복잡해진다는 모형은 가정과 고고학 증거 양쪽에서 비판받았다 ([Vaesen et al. 2016](https://doi.org/10.1073/pnas.1520288113) (전문 미확인)). 규모만으로는 설명이 부족하다.

연결을 늘리는 것이 늘 좋지도 않다. 6인 집단 24개를 비교한 실험에서 두 갈래의 핵심 혁신을 모두 찾은 집단은 완전 연결 조건에서는 없었고, 부분 연결 조건에서는 12개 중 7개였다. 완전 연결 집단은 초반에 앞섰지만 일찍 정체했다 ([Derex & Boyd 2016](https://doi.org/10.1073/pnas.1518798113)). 반대로 16인 집단의 온라인 실험 256회에서는 정보가 빨리 퍼지는 네트워크가 더 높은 점수를 냈다 ([Mason & Watts 2012](https://doi.org/10.1073/pnas.1110069108)). 두 실험은 과제의 구조가 다르며, 어느 쪽이 현실의 연구에 가까운지는 미해결이다.

"다양성이 능력을 이긴다"는 명제도 같은 방식으로 제한해야 한다. 원래의 계산 모형은 무작위로 뽑은 집단이 최고 성과자 집단을 앞설 수 있음을 보였다 ([Hong & Page 2004](https://doi.org/10.1073/pnas.0403723101) (전문 미확인)). 후속 연구는 이 결과를 재현하면서도, 문제에 규칙성이 있어 전문성이 다른 문제로 옮겨 갈 때는 최고 성과자 집단이 앞선다는 것을 보였다 ([Grim et al. 2019](https://doi.org/10.1086/701070)). 다양성은 문제가 낯설수록 가치가 크다고 읽는 편이 안전하다.

팀 규모에서도 역할이 나뉜다. 6,500만 건이 넘는 논문, 특허, 소프트웨어를 분석한 연구에서 작은 팀은 새 흐름을 여는 경향이, 큰 팀은 기존 흐름을 발전시키는 경향이 있었다 ([Wu et al. 2019](https://doi.org/10.1038/s41586-019-0941-9) (전문 미확인)). 이 연구가 쓴 지표는 1절에서 말한 논쟁의 지표와 같은 계열이므로 해석에 주의가 필요하다.

### 2.2 검증: 축적의 조건

틀린 결과 위에는 쌓을 수 없다. 심리학 연구 100건을 다시 수행했을 때 원 연구의 97%가 통계적으로 유의했던 반면 재현에서는 36%만 유의했다 ([Open Science Collaboration 2015](https://doi.org/10.1126/science.aac4716) (전문 미확인)). 한 분야의 결과이므로 과학 전체의 비율로 일반화할 수는 없다.

생성형 AI는 이 단계의 부담을 키울 수 있다. 프리프린트 약 210만 건을 분석한 연구에서 대규모 언어 모형 사용이 감지된 저자의 산출은 저장소에 따라 36.2~59.8% 늘었다. 동시에, 사람이 쓴 글에서는 품질의 신호이던 문장의 복잡성이 AI를 쓴 글에서는 낮은 평가와 연결되었다 ([Kusumegi et al. 2025](https://doi.org/10.1126/science.adw3000)). 겉모습으로 품질을 가리기 어려워졌다는 뜻이다. 이 연구는 관찰 연구이며 저자들도 인과를 주장하지 않는다.

### 2.3 집중: 대체로 체감하는 수익

연구비 집중의 근거는 생각보다 약하다. 문헌 92편을 검토한 고찰에서 연구비 규모와 성과를 다룬 19편 중 17편이 음의 관계, 무관계, 또는 일정 규모 이상에서의 정체나 체감을 보고했다 ([Aagaard et al. 2020](https://doi.org/10.1162/qss_a_00002)). 캐나다 연구자 자료에서도 영향력은 연구비에 대해 체감했다 ([Fortin & Currie 2013](https://doi.org/10.1371/journal.pone.0065263)). 다만 증거가 북미와 의생명 분야에 치우쳐 있고 성과를 주로 논문 지표로 쟀다. 입자가속기처럼 최소 규모가 있는 사업에는 그대로 적용할 수 없다.

집중의 액수만큼 방식도 중요하다. 초기 실패를 용인하고 장기 성과를 보상하는 지원을 받은 생명과학자는 비슷한 경력의 비교 집단보다 영향력이 큰 논문을 훨씬 자주 냈고, 연구 방향도 더 새로운 쪽으로 옮겼다 ([Azoulay et al. 2011](https://doi.org/10.1111/j.1756-2171.2011.00140.x) (전문 미확인)).

### 2.4 확산: 이미 있는 해법의 도달

새로운 발명만큼 이미 있는 기술의 도달이 중요하다. 166개국 15개 기술을 분석한 연구는 발명 뒤 채택까지 평균 45년이 걸렸고, 채택 시차의 차이가 국가 간 1인당 소득 격차의 최소 25%를 설명한다고 추정했다 ([Comin & Hobijn 2010](https://doi.org/10.1257/aer.100.5.2031)). 이 수치는 모형의 가정에 의존한다.

개방은 확산이면서 탐색이기도 하다. 유전자 조작 생쥐의 지식재산 제약이 완화된 뒤 후속 연구가 늘었고, 특히 더 다양한 연구 경로가 열렸다 ([Murray et al. 2016](https://doi.org/10.1257/pol.20140062) (전문 미확인)).

### 2.5 참여: 쓰이지 못한 인지자원

인지자원은 늘릴 수 있고, 이미 있는 것도 다 쓰이지 않는다. 준실험 연구의 메타분석은 교육 1년이 지능검사 점수를 약 1~5점 높인다고 추정했다 ([Ritchie & Tucker-Drob 2018](https://doi.org/10.1177/0956797618774253) (전문 미확인)). 미국에서 소득 상위 1% 가정의 자녀가 발명가가 될 확률은 중위 이하 가정 자녀의 약 10배였고, 초등 3학년 수학 점수는 소득 격차의 3분의 1 미만만 설명했다. 여성, 소수자, 저소득층 자녀가 고소득층 백인 남성과 같은 비율로 발명한다면 발명가 수는 약 4배가 된다 ([Bell et al. 2019](https://doi.org/10.1093/qje/qjy028)). 이는 단순 환산이며, 저자들은 그만큼 후생이 늘어난다는 뜻은 아니라고 밝힌다.

AI는 개인의 능력을 넓히면서 집단의 탐색 범위를 좁힐 수 있다. 자연과학 논문 4,130만 편을 분석한 연구에서 AI를 쓴 연구자는 논문을 3.02배 냈지만, AI 연구가 다루는 주제의 범위는 4.63% 좁았다 ([Hao et al. 2026](https://doi.org/10.1038/s41586-025-09922-y)). 짧은 이야기를 쓰는 실험에서도 AI의 아이디어를 받은 글은 더 창의적이라는 평가를 받았지만 서로 더 비슷했다 ([Doshi & Hauser 2024](https://doi.org/10.1126/sciadv.adn5290)).

## 3. 최소 배분 모형

### 3.1 설정

접근법 $M$개가 있고, 접근법 $i$의 품질은 $\theta_i=e^{sZ_i}$, $Z_i\sim N(0,1)$이다. 평가자는 $\theta_i$를 직접 보지 못하고 신호 $y_i=\ln\theta_i+\sigma\varepsilon_i$, $\varepsilon_i\sim N(0,1)$만 본다. $\sigma$가 작을수록 검증이 정확하다. 자원 $x$를 받은 접근법은 $\theta_i x^{\beta}$를 산출하며, $\beta<1$이면 수익이 체감한다. 총자원은 $M$이다.

- **분산:** 모두에게 1씩 준다.
- **집중:** 신호가 가장 높은 $k=qM$개에 $1/q$씩 준다.

### 3.2 집중의 조건

**명제.** $M\to\infty$일 때 집중의 산출이 분산의 산출보다 크다는 것은 다음과 동치이다.

$$\beta>\beta^*=1-\frac{\ln G}{\ln(1/q)},\qquad G=\frac{\Phi(\rho s-z_q)}{q},\quad \rho=\frac{s}{\sqrt{s^2+\sigma^2}},\quad z_q=\Phi^{-1}(1-q)$$

**증명.** 접근법당 산출은 분산에서 $E[\theta]$, 집중에서 $q\,q^{-\beta}E[\theta\mid\text{선택}]$이다. 그 비는 $q^{1-\beta}G$이며, 여기서 $G=E[\theta\mid\text{선택}]/E[\theta]$이다. $q^{1-\beta}G>1$에 로그를 취하면 위의 부등식을 얻는다. $G$는 다음과 같이 구한다. 표준화한 신호 $Y$와 $Z$는 상관계수 $\rho$인 이변량 정규분포를 따르므로, $e^{sZ}/E[e^{sZ}]$로 측도를 바꾸면 $Y\sim N(\rho s,1)$이 된다. 따라서 $G=P(Y'>z_q)/q=\Phi(\rho s-z_q)/q$이다. $\blacksquare$

$G$는 $\sigma$에 대해 감소하고 $\sigma\to\infty$이면 1로 수렴한다. 따라서 $\beta^*$는 1로 올라간다. **평가가 무의미해지면 수익이 체감하는 한 집중은 분산을 이길 수 없다.** 이 명제는 알려진 정규 선별 공식의 간단한 응용이며, 새로운 수학적 결과로 주장하지 않는다.

### 3.3 수치 결과

$s=1$, $q=0.1$일 때 임계값은 다음과 같다.

| 평가 잡음 $\sigma$ | 선별 이득 $G$ | 임계 규모수익 $\beta^*$ |
|---:|---:|---:|
| 0 | 3.89 | 0.41 |
| 0.5 | 3.49 | 0.46 |
| 1 | 2.83 | 0.55 |
| 2 | 2.02 | 0.69 |
| 4 | 1.49 | 0.83 |
| 8 | 1.24 | 0.91 |

$M=1000$, 반복 4,000회의 몬테카를로 모의실험 18개 조건에서 산출비는 공식과 0.3% 이내로 일치했다.

![평가 잡음에 따른 임계 규모수익](../figures/fig1_threshold.svg)

**그림 1.** 집중이 유리한 영역은 평가가 정확하고 규모수익이 클 때 넓어진다. 곡선은 명제의 $\beta^*$($s=1$, $q=0.1$), 점은 모의실험(채운 점은 집중 우세, 빈 점은 분산 우세)이다.

### 3.4 검증 없는 생산의 증가

이번에는 채택 수를 10개로 고정하고 후보 수 $M$을 늘린다. 총검증 노력 $V$를 모든 후보에 고르게 나누면 신호의 분산은 $M/V$가 된다. 후보가 늘면 뛰어난 후보가 섞일 가능성은 커지지만 각 후보를 가려내는 힘은 약해진다.

$V=100$일 때 채택물의 평균 품질은 후보 160개에서 무작위 채택의 2.86배로 가장 높았고, 후보 10,240개에서는 1.39배로 떨어졌다. $V=300$이면 최고점이 후보 320개의 3.84배로 옮겨 간다(조사한 격자 기준).

![후보 수와 채택물의 품질](../figures/fig2_flood.svg)

**그림 2.** 총검증 노력이 고정되면 후보의 증가는 어느 지점부터 채택물의 품질을 낮춘다. 오차 막대는 평균의 95% 신뢰구간(조건당 4,000회 반복)으로, 대부분 기호보다 작다.

이 결과는 검증을 모든 후보에 고르게 나눈다는 가정에 의존한다. 평가자가 일부 후보만 골라 깊이 본다면 품질의 하락을 피할 수 있다. 이는 접수량 제한, 사전 점검, 단계별 심사가 왜 필요한지를 설명한다.

## 4. 주체별 함의

아래는 2절의 증거와 3절의 모형에서 끌어낸 제안이며, 효과가 검증된 처방은 아니다.

| 주체 | 맡기 좋은 단계 | 제안 | 주의할 실패 |
|---|---|---|---|
| 개인 | 탐색, 검증 | 작고 완결된 공개 기여, 재현과 검토 | 산출량 경쟁, 판단의 외주화 |
| 기업 | 집중, 확산 | 검증된 해법의 비용 절감과 보급 | 독점, 단기 지표 |
| 국가 | 참여, 탐색 | 교육과 기초연구, 단계별 지원과 철회 조건 | 평가 능력 없는 선택과 집중 |
| 사회 | 검증 | 실패의 용인, 반박의 자유, 검토 노동의 보상 | 동조 압력 |

국가의 '선택과 집중'은 모형이 가장 직접 말해 주는 영역이다. 집중의 규모를 정하기 전에 두 가지를 물어야 한다. 이 분야의 규모수익은 얼마인가, 그리고 우리는 좋은 후보를 얼마나 정확히 가려내는가. 두 번째 답이 "잘 모른다"라면 먼저 넓게 작은 지원을 하고, 결과로 평가의 정확도를 높인 다음 집중하는 순서가 합리적이다.

모형에는 되돌릴 수 없는 피해가 없다. 병원체나 핵무기처럼 실패를 고칠 기회가 없는 분야에서는 시도를 늘리는 것 자체가 위험이므로, 속도보다 안전장치가 먼저라는 별도의 판단이 필요하다.

## 5. 개인은 무엇을 할 수 있는가

1. **검증한다.** 재현, 코드 검토, 출처 대조는 소속 없이도 할 수 있다. 3.4절에 따르면 후보가 넘칠수록 총검증 노력 $V$를 늘리는 기여의 가치가 커진다.
2. **제출량을 스스로 제한한다.** AI로 만든 기여 10건을 보내기보다 스스로 검증한 1건을 보낸다. 검토자의 시간이 공유 자원이기 때문이다.
3. **한 분야를 깊게 알고 이웃 분야와 느슨하게 연결한다.** 완전 연결 집단이 일찍 정체한 실험은, 유행하는 답을 바로 베끼지 않는 시간이 가치 있을 수 있음을 시사한다. 반대 실험 결과도 있으므로 원칙이 아니라 시도할 만한 전략이다.
4. **완결된 것을 공개한다.** 데이터, 코드, 실패한 결과까지 남이 이어 쓸 수 있는 형태로 남긴다.
5. **한 사람에게 노출의 기회를 준다.** 어린 시절 혁신에 노출된 경험이 발명 가능성을 높인다는 증거는, 가르치고 보여 주는 일이 인지자원을 늘리는 일임을 뜻한다.

## 6. 반증 가능한 예측

- **P1.** 평가의 예측력이 낮은 분야일수록 연구비 집중도와 분야 전체 성과의 관계가 약하거나 음일 것이다. 평가 예측력이 낮은데도 집중이 일관되게 더 나은 성과를 낸다면 3절의 설명은 틀렸다.
- **P2.** 심사 인력이 그대로인 채 AI로 투고가 늘어난 학술지나 오픈소스 저장소에서는 채택물의 사후 품질(정정, 되돌림, 재현 실패로 측정)이 나빠질 것이다. 접수량을 제한한 곳에서는 악화가 작아야 한다.
- **P3.** 규칙성이 낮은 새 문제에서는 다양한 팀이, 규칙성이 높은 문제에서는 전문가 팀이 유리할 것이다.

## 7. 한계

- 서술적 종합이므로 문헌 선택에 편향이 있을 수 있고, 여러 문헌은 전문을 확인하지 못했다.
- 모형은 접근법 사이의 상호작용, 학습, 시간, 최소 투자 규모, 전략적 행동을 다루지 않는다. 총산출이 아니라 최고 성과 하나가 중요한 문제에서는 결론이 달라질 수 있다.
- $\beta$와 $\sigma$를 실제 자료로 추정하지 않았다. 따라서 특정 국가나 분야에 집중이 옳은지 판단하지 않는다.
- 연구비 문헌의 결론을 인류 발전 전체로 넓히는 것은 유추이다.
- 다섯 단계라는 구분은 분석을 위한 틀이며, 그 자체를 검정하지는 않았다.

## 8. 결론

다양성과 집중은 반대말이 아니라 순서이다. 둘을 잇는 것이 검증이며, 검증이 약할수록 집중의 근거도 약해진다. 만들어 내는 비용이 빠르게 떨어지는 시기에는 무엇이 맞는지 확인하는 능력이 발전의 속도를 정할 수 있다. 이 일은 개인이 오늘 시작할 수 있다.

## 자료, 코드, AI 사용

모든 수치는 `code/model.py`로 재현된다. 연구 질문과 문제 설정은 저자가 제시했고, 문헌 조사, 모형, 코드, 원고 초안은 Anthropic의 AI 모델 Claude를 사용해 작성했다. 문헌 다수는 자동 요약을 거쳐 확인했으므로 수치를 재인용할 때는 원문을 대조해야 한다.

## 참고문헌

- Aagaard, K., Kladakis, A., & Nielsen, M. W. (2020). Concentration or dispersal of research funding?. *Quantitative Science Studies*, 1(1), 117-149. https://doi.org/10.1162/qss_a_00002
- Azoulay, P., Graff Zivin, J. S., & Manso, G. (2011). Incentives and creativity: Evidence from the academic life sciences. *The RAND Journal of Economics*, 42(3), 527-554. https://doi.org/10.1111/j.1756-2171.2011.00140.x
- Bell, A., Chetty, R., Jaravel, X., Petkova, N., & Van Reenen, J. (2019). Who becomes an inventor in America? The importance of exposure to innovation. *The Quarterly Journal of Economics*, 134(2), 647-713. https://doi.org/10.1093/qje/qjy028
- Bloom, N., Jones, C. I., Van Reenen, J., & Webb, M. (2020). Are ideas getting harder to find?. *American Economic Review*. https://doi.org/10.1257/aer.20180338
- Comin, D., & Hobijn, B. (2010). An exploration of technology diffusion. *American Economic Review*, 100(5), 2031-2059. https://doi.org/10.1257/aer.100.5.2031
- Derex, M., & Boyd, R. (2016). Partial connectivity increases cultural accumulation within groups. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.1518798113
- Doshi, A. R., & Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*. https://doi.org/10.1126/sciadv.adn5290
- Fortin, J.-M., & Currie, D. J. (2013). Big science vs. little science: How scientific impact scales with funding. *PLoS ONE*. https://doi.org/10.1371/journal.pone.0065263
- Grim, P., Singer, D. J., Bramson, A., Holman, B., McGeehan, S., & Berger, W. J. (2019). Diversity, ability, and expertise in epistemic communities. *Philosophy of Science*, 86(1), 98-123. https://doi.org/10.1086/701070
- Hao, Q., Xu, F., Li, Y., & Evans, J. (2026). Artificial intelligence tools expand scientists' impact but contract science's focus. *Nature*, 649(8099), 1237-1243. https://doi.org/10.1038/s41586-025-09922-y
- Holst, V., Algaba, A., Tori, F., Wenmackers, S., & Ginis, V. (2024). Dataset artefacts are the hidden drivers of the declining disruptiveness in science. *arXiv*. https://doi.org/10.48550/arXiv.2402.14583
- Hong, L., & Page, S. E. (2004). Groups of diverse problem solvers can outperform groups of high-ability problem solvers. *Proceedings of the National Academy of Sciences*, 101(46), 16385-16389. https://doi.org/10.1073/pnas.0403723101
- Kusumegi, K., Yang, X., Ginsparg, P., de Vaan, M., Stuart, T., & Yin, Y. (2025). Scientific production in the era of large language models. *Science*. https://doi.org/10.1126/science.adw3000
- Mason, W., & Watts, D. J. (2012). Collaborative learning in networks. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.1110069108
- Murray, F., Aghion, P., Dewatripont, M., Kolev, J., & Stern, S. (2016). Of mice and academics: Examining the effect of openness on innovation. *American Economic Journal: Economic Policy*, 8(1), 212-252. https://doi.org/10.1257/pol.20140062
- Muthukrishna, M., & Henrich, J. (2016). Innovation in the collective brain. *Philosophical Transactions of the Royal Society B*. https://doi.org/10.1098/rstb.2015.0192
- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716. https://doi.org/10.1126/science.aac4716
- Park, M., Leahey, E., & Funk, R. J. (2023). Papers and patents are becoming less disruptive over time. *Nature*, 613(7942), 138-144. https://doi.org/10.1038/s41586-022-05543-x
- Park, M., Leahey, E., & Funk, R. J. (2025). Robust evidence for declining disruptiveness: Assessing the role of zero-backward-citation works. *arXiv*. https://doi.org/10.48550/arXiv.2503.00184
- Ritchie, S. J., & Tucker-Drob, E. M. (2018). How much does education improve intelligence? A meta-analysis. *Psychological Science*, 29(8), 1358-1369. https://doi.org/10.1177/0956797618774253
- Vaesen, K., Collard, M., Cosgrove, R., & Roebroeks, W. (2016). Population size does not explain past changes in cultural complexity. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.1520288113
- Wu, L., Wang, D., & Evans, J. A. (2019). Large teams develop and small teams disrupt science and technology. *Nature*, 566(7744), 378-382. https://doi.org/10.1038/s41586-019-0941-9

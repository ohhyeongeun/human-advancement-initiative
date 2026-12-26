# 다양성, 검증, 집중: 인류 발전의 병목

> 인류를 더 발전시키려면 무엇을 해야 하는가? 개인은 무엇을 할 수 있는가?

이 물음을 문헌 종합과 작은 수학 모형으로 다룬 작업 논문입니다. **동료평가를 거치지 않았습니다.**

**[논문 v0.2.1 읽기 (Markdown)](paper/paper.md)** · **[PDF](paper/paper.pdf)** · [LaTeX](paper/paper.tex) · [참고문헌 BibTeX](paper/references.bib) 

**번역:** [English (PDF)](paper/paper.en.pdf) · [简体中文 (PDF)](paper/paper.zh.pdf). 한국어판이 원본입니다.

## 핵심 주장

1. 다양성, 검증, 집중, 확산, 참여는 경쟁하는 답이 아니라 한 과정의 단계입니다. 가장 막힌 단계에 투자하는 것이 합리적입니다.
2. 자원 집중은 규모수익이 임계값을 넘을 때만 고른 분배보다 낫고, 그 임계값은 **평가가 부정확할수록 높아집니다.**
3. 실제 심사 자료로 시험하니 **공식은 집중의 이득을 과대 예측했습니다.** 심사 점수가 소수의 대형 성공작을 가려내지 못했기 때문입니다.
4. 그래서 공식 대신 과거 기록으로 이득을 직접 추정하고, 불확실하면 판단을 보류하는 도구 `decide.py`를 제안합니다.

![평가 잡음에 따른 임계 규모수익](figures/fig1_threshold.svg)

![신뢰도와 선별 이득의 검증](figures/fig3_validation.svg)

> **공식의 임계값을 실무 결정에 쓰지 마세요.** 검증 결과와 `decide.py`의 사용 조건은 [validation.md](validation.md)에 있습니다.

검증은 한 학회의 자료로만 했고, 도구는 아직 실제 기관에서 시험하지 않았습니다. [한계](paper/paper.md#8-한계)를 함께 읽어 주세요.

## 재현

이 폴더에서 실행합니다.

```bash
pip install -r requirements.txt
python code/model.py     # results/*.csv
python code/figures.py   # figures/fig1, fig2
python code/validate.py iclr26v1.parquet   # 4절의 검증 (자료는 validation.md 참고)
```

난수 시드는 고정되어 있습니다.

## 반박과 기여

틀린 인용, 빠진 반대 증거, 모형의 오류를 이슈로 알려 주세요. 논문의 [반증 가능한 예측](paper/paper.md#7-반증-가능한-예측)을 실제 자료로 검정하는 기여를 특히 환영합니다.

## 관련 저장소

[상위 이니셔티브](../../README.md) · [cognitive-resource-project](https://github.com/ohhyeongeun/cognitive-resource-project)

## 라이선스

논문과 그림은 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 코드는 [MIT](LICENSE)입니다. 원고 작성에 AI(Claude)를 사용했으며 자세한 내용은 논문 끝에 있습니다. 이 폴더의 라이선스는 저장소 전체의 Apache-2.0과 별개입니다.

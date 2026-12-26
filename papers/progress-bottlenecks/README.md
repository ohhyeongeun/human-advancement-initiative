# 다양성, 검증, 집중: 인류 발전의 병목

> 인류를 더 발전시키려면 무엇을 해야 하는가? 개인은 무엇을 할 수 있는가?

이 물음을 문헌 종합과 작은 수학 모형으로 다룬 작업 논문입니다. **동료평가를 거치지 않았습니다.**

**[논문 읽기 (Markdown)](paper/paper.md)** · **[PDF](paper/paper.pdf)** · [LaTeX](paper/paper.tex) · [참고문헌 BibTeX](paper/references.bib) · [English abstract](paper/paper.md#abstract)

## 핵심 주장

1. 다양성, 검증, 집중, 확산, 참여는 경쟁하는 답이 아니라 한 과정의 단계입니다. 가장 막힌 단계에 투자하는 것이 합리적입니다.
2. 자원 집중은 규모수익이 임계값을 넘을 때만 고른 분배보다 낫고, 그 임계값은 **평가가 부정확할수록 높아집니다.**
3. 검증 노력이 그대로인데 후보만 늘어나면 채택된 결과물의 품질은 오르다가 떨어집니다. AI로 생산이 쉬워진 시기에는 검증이 개인의 희소한 기여가 될 수 있습니다.

![평가 잡음에 따른 임계 규모수익](figures/fig1_threshold.svg)

> **2026-12-26 검토 결과:** 실제 심사 자료로 시험한 결과, 논문의 공식은 집중의 이득을 과대 예측했습니다. 공식을 실무 결정에 쓰지 마세요. 자세한 결과와 이를 대신하는 도구 `decide.py`는 [validation.md](validation.md)에 있습니다.

두 번째와 세 번째 주장은 단순한 모형의 결과이며, 실제 자료로 추정한 것이 아닙니다. [한계](paper/paper.md#7-한계)를 함께 읽어 주세요.

## 재현

이 폴더에서 실행합니다.

```bash
pip install -r requirements.txt
python code/model.py     # results/*.csv
python code/figures.py   # figures/*.svg
```

난수 시드는 고정되어 있습니다.

## 반박과 기여

틀린 인용, 빠진 반대 증거, 모형의 오류를 이슈로 알려 주세요. 논문의 [반증 가능한 예측](paper/paper.md#6-반증-가능한-예측)을 실제 자료로 검정하는 기여를 특히 환영합니다.

## 관련 저장소

[상위 이니셔티브](../../README.md) · [cognitive-resource-project](https://github.com/ohhyeongeun/cognitive-resource-project)

## 라이선스

논문과 그림은 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 코드는 [MIT](LICENSE)입니다. 원고 작성에 AI(Claude)를 사용했으며 자세한 내용은 논문 끝에 있습니다. 이 폴더의 라이선스는 저장소 전체의 Apache-2.0과 별개입니다.

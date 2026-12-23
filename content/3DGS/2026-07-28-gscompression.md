---
title: GS Compression
date: 2026-07-28
tags:
  - 3DGS
  - Compression
---
# GS Compression

> **3DGS 한계 (속성 값 약 60개로 큰 용량 차지)**
> 
> **→ 암묵적 속성 추정**
> 
> **위치기반 feature와 MLP로 추정하여 복원**


1. m360_outdoor = ["bicycle", "flowers", "garden", "stump", "treehill"]
2. m360_indoor = ["room", "counter", "kitchen", "bonsai"]
3. t&t = ["truck", "train"]
4. db = ["drjohnson", "playroom"] : 실내 방

# Metric

PSNR  
: 최대 신호 대 잡음비  
높을수록.. 이미지와 픽셀 값 유사

SSIM  
: 구조적 유사도  
픽셀 값비교를 넘어 밝기, 대비, 구조적 특징을 종합적으로 비교  
1에 가까울수록 완벽 재현

LPIPS  
: 딥러닝 CNN 등을 활용하여 인간이 보기에 얼마나 유사한가?  
낮을수록... 두 이미지 비슷

Time  
: Training 하는데 걸린 시간

# Dataset

treehill, truck, playroom

```python
python full_eval.py -m360 /data/dataset/StaticScene/MipNeRF_360 -tat /data/dataset/StaticScene/TanksAndTemples -db /data/dataset/StaticScene/DeepBlending --output_path /data/doyeon/3DGS/name
```

# [**ms**](https://arxiv.org/pdf/2403.14166)

## 1. 개념

1. 초기문제

3DGS : densification이 gradient기반

→ 특정 영역에 뭉침. 낭비가 흔하다.

“Gaussian이 애초에 왜 이렇게 많이 필요한가?”

1. Gaussian의 공간 분포 재구성

blur split 뭉친 영역의 분리, depth reinitialization 깊이정보로 다시 뿌리기

intersection-preserving sampling 최종 Gaussian 수 줄이기.
## 2. 논문 결과

||SSIM (높)|PSNR (높)|LPIPS (낮)|Num|
|---|---|---|---|---|
|m360|0.645|22.72|0.312|0.49|
|tat|0.874|25.09|0.159|0.20|
|db|0.912|30.49|0.250|0.35|

||SSIM (높)|PSNR (높)|LPIPS (낮)|
|---|---|---|---|
|m360 (treehill)|0.645|22.72|0.312|
|tat (truck)|0.874|25.09|0.159|
|db (playroom)|0.912|30.49|0.250|

## 3. 실험 결과
### 2) ms

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.653|22.71|0.313|1188|||
|19:8|||||||
|tat (truck)|0.873|25.07|0.160|876|||
|14:6|||||||
|db (playroom)|0.912|30.46|0.249|1119|||
|18:65|||||||

### 1) truck/ms

```json
{
 "ours_30000": {
  "SSIM": 0.8732856512069702,
  "PSNR": 25.06503677368164,
  "LPIPS": 0.1601969301700592
 }
}
```

- iteration 30,000
- size 51,486KB
- Gaussian 212,580 (21만)

# [msv2](https://arxiv.org/pdf/2411.12788)

## 2. 논문 결과

||SSIM (높)|PSNR (높)|LPIPS (낮)|Num|Train|
|---|---|---|---|---|---|
|m360|0.821|27.33|0.215|0.62|3:34|
|tat|0.841|23.14|0.186|0.35|2:22|
|db|0.912|30.08|0.240|0.240|2:45|

## 3. 실험 결과

### 2) msv2

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.651||||||
|(-0.17)|22.69||||||
|(-4.64)|0.320||||||
|(-0.105)|184||||||
|3:06|||||||
|tat (truck)|0.877||||||
|(+0.035)|25.17||||||
|(+2.03)|0.147||||||
|(-0.039)|172||||||
|2:87|||||||
|db (playroom)|0.913|30.56|0.242|224|||
|3:73|||||||

### 3) bicycle / train / drjohnson

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|bicycle|0.771|25.24|0.221|187|||
|train|0.805|21.22|0.222|177|||
|drjohnson|0.910|29.61|0.237|210|||

### 1) truck/msv2

```json
{
 "ours_18000": {
  "SSIM": 0.8759682774543762,
  "PSNR": 24.969722747802734,
  "LPIPS": 0.14836888015270233
 }
}
TIME : 162.00537633895874
```

- iteration 18,000
- size 85.120KB
- Gaussian 351,457 (35만)

# [OMG](https://arxiv.org/pdf/2503.16924)

## 1. 개념

극단적 개수 감소

1. local distinctiveness scoring

가까운 Gaussian 중 정말로 구별되는 정보를 담은 것만 남기고 중복 제거

1. Sub-Vector Quantization (SVQ)

각 가우시안의 속성 벡터를 여러 sub-vector로 쪼갠 뒤 각각을 VQ로 압축

## 2. 논문 결과

OMG-XS

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.647|22.60|0.357|19m 40s|479520|4.64|
|tat (truck)|0.878|25.25|0.144|11:30|257649|3.49|
|db (playroom)|0.910|30.18|0.253|14:51|404237|3.82|

## 3. 실험 결과

### 2) XS

| | SSIM (높) | PSNR (높) | LPIPS (낮) | Time | Num | Size  
(MB) |  
| --- | --- | --- | --- | --- | --- | --- |  
| m360 (treehill) | 0.647 | 22.63 | 0.359 | 1837  
30:37  
(+11m) | 482121 | 4.67 |  
| tat (truck) | 0.871 | 25.05 | 0.158 | 1031  
17:11  
(+6m) | 271391 | 2.66  
(-0.83) |  
| db (playroom) | 0.908 | 29.98 | 0.259 | 1306  
21:46  
(+7m) | 310713  
(-93,524) | 2.96  
(-0.86) |

### 1) truck/XS

```json
{
 "ours_30000": {
  "SSIM": 0.8713834285736084,
  "PSNR": 24.98332405090332,
  "LPIPS": 0.1586245894432068
 }
}
```

- iteration 30,000
- size 65,534KB
- Gaussian 270,582 (27만)

# [[2026-11-14-eggs|EGGS]]

## 3. 실험 결과

### 2)

XS-10

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.649|22.54|0.352|491|438820|4.14|
|tat (truck)|0.864|24.64|0.173|370|206560|2.02|
|db (playroom)|0.910|30.43|0.258|399|292735|2.78|

M-10

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.653|22.87|0.341|501|541903|5.11|
|tat (truck)|0.873|25.19|0.158|375|261033|2.53|
|db (playroom)|0.907|29.93|0.253|397|364495|3.41|

XL-10

||SSIM (높)|PSNR (높)|LPIPS (낮)|Time|Num|Size|
|---|---|---|---|---|---|---|
|m360 (treehill)|0.651|22.73|0.339|510|600089|5.64|
|tat (truck)|0.874|25.12|0.155|376|298502|2.87|
|db (playroom)|0.913|30.48|0.248|397|379808|3.55|

### 1) truck

XS-10

```json
{
 "ours_None": {
  "SSIM": 0.8630258440971375,
  "PSNR": 24.62509536743164,
  "LPIPS": 0.17442625761032104
 }
}
TIME : 382.5301127433777
```

- iteration 20,000
- size 50,341
- Gaussian 207,853 (20만)

M-10

```json
{
 "ours_None": {
  "SSIM": 0.870981752872467,
  "PSNR": 25.08466339111328,
  "LPIPS": 0.16262613236904144
 }
}
TIME : 396.1818332672119
```

- iteration 20,000
- size 61,270KB
- Gaussian 252,979 (25만)

XL-10

```json
{
 "ours_None": {
  "SSIM": 0.8741357922554016,
  "PSNR": 25.18657684326172,
  "LPIPS": 0.1550869345664978
 }
}
TIME : 389.3646740913391
```

- iteration 20,000
- size 72,447KB
- Gaussian 299,129 (30만)
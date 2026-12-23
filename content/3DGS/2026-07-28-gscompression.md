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

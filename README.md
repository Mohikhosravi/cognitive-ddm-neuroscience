# Computational Modeling of Cognitive Decision-Making
Bayesian & Drift Diffusion Model Analysis of Response Time Distributions

## Overview
This project implements computational neuroscience models to investigate 
the Speed-Accuracy Tradeoff (SAT) in cognitive decision-making tasks.
Using the Drift Diffusion Model (DDM), I simulated and analyzed how 
task difficulty affects response time distributions and accuracy.

## Scientific Question
How does cognitive load affect the speed and accuracy of perceptual 
decision-making, and can we model this computationally?

## Methods
- Drift Diffusion Model (DDM): Simulated neural evidence accumulation
- Response Time Analysis: Compared RT distributions across conditions
- Speed-Accuracy Tradeoff: Quantified the relationship between 
  task difficulty, RT, and accuracy

## Key Findings
- Easy tasks (drift=0.8): Mean RT ~0.5s, Accuracy ~99%
- Hard tasks (drift=0.3): Mean RT ~1.5s, Accuracy ~86%
- Hard conditions show wider RT distributions — consistent with 
  increased neural noise during difficult decisions

## Tools
Python | NumPy | Matplotlib | Pandas | PyDDM

## Relevance
This project connects to core research in computational cognitive 
neuroscience, particularly work on perceptual decision-making in 
labs at UBC, McGill, and UdeM.

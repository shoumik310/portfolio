---
title: Churn Signals — an ML experiment
date: 2025-01
tags: Python, scikit-learn, pandas, ML
summary: An interpretable churn-prediction study comparing gradient boosting against a simple logistic baseline on subscription data.
draft: false
---

# Churn Signals

An exploratory machine-learning project asking a practical question: can we predict which subscribers are about to cancel, *and* explain why in terms a product team can act on?

## Dataset

A synthetic subscription dataset of ~40k accounts with usage, billing, and support-ticket features. All data is fictional and generated for the experiment.

## Approach

1. Establish a transparent logistic-regression baseline
2. Train a gradient-boosted model and compare lift
3. Use SHAP values to check that the model's reasoning is sensible
4. Translate the top drivers into plain-language retention levers

## Findings

- The boosted model improved recall on at-risk accounts by roughly 18% over the baseline
- Support-ticket sentiment and a drop in weekly active days were the strongest signals
- Interpretability mattered more than the last point of accuracy — a model nobody trusts never ships

## Tech

Python, pandas, and scikit-learn, with SHAP for explanations and matplotlib for the write-up figures. The full notebook and a reproducible environment file are in the repo.

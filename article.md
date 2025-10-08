# BlueVision: Using AI to Protect Life Below Water (SDG 14)

**Author:** Schevill Lynder

## Abstract
Marine ecosystems face threats from climate change, illegal fishing, and pollution. BlueVision harnesses the power of Artificial Intelligence to detect and respond to these threats in real time. By analyzing satellite images and drone data, it identifies coral bleaching and marine pollution hotspots, helping stakeholders protect biodiversity more effectively.

## Problem Statement
Over 70% of our planet is covered by oceans, yet marine life is under severe threat. Coral reefs — vital to marine biodiversity — are bleaching at alarming rates due to rising temperatures. Detecting these events manually is costly and slow, making timely intervention difficult.

## Approach & Methodology
BlueVision integrates three AI components:
1. **Supervised Learning (CNN)** — classifies marine images into healthy coral, bleached coral, and pollution zones.
2. **Unsupervised Learning (K-Means)** — groups areas by similar risk levels, revealing hidden threat patterns.
3. **NLP Module** — processes marine patrol text reports to flag illegal fishing or pollution.
4. **Visualization Dashboard** — maps the results for rapid decision-making.

## Demo Results (example)
In the included Colab demo using a small labeled subset and synthetic images:
- CNN baseline achieves strong performance on the small demo dataset.
- Clustering groups high-risk areas for prioritized action.
- The NLP module flags urgent patrol reports with high recall.

## Impact
BlueVision can be used by conservation organizations, environmental agencies, and researchers to monitor ocean health more efficiently. It turns raw data into actionable insights — helping achieve SDG 14: Life Below Water.

## Next Steps
- Integrate larger real-world datasets (CoralNet, NOAA).
- Add probabilistic forecasts and ensemble models.
- Pilot with local NGOs and marine agencies.


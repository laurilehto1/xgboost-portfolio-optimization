# XGBoost-Based Return Prediction for Mean-Variance Portfolio Optimization on the OMXH

Bachelor's thesis, Aalto University, 2026 · Lauri Lehto · [Thesis PDF](thesis/bachelor_Lehto_Lauri_2026.pdf)

## Abstract

This thesis applies an XGBoost-based mean-variance portfolio optimization pipeline, originally proposed for the Korean KOSPI market, to the Helsinki Stock Exchange (OMXH). XGBoost predicts each constituent's returns from daily closing prices. The predictions feed a mean-variance optimizer that rebalances every 14 days. The pipeline is compared against a perfect-foresight portfolio and the 1/N equal-weight portfolio. It outperforms 1/N in almost every case but stays further from perfect foresight than on KOSPI. The results do not give enough evidence that the pipeline generalizes to the OMXH.

## Usage

```bash
pip install -r requirements.txt
jupyter notebook notebooks/xgboost_mv_omxh.ipynb
```

In Google Colab, copy `data/` to `MyDrive/thesis_data/` first.

Data: daily closing prices of 23 OMXH constituents (2021-06-30 to 2026-06-29) from Yahoo Finance via `yfinance`, included in `data/`.

## License

Code: MIT. Thesis: CC BY-NC-SA 4.0.

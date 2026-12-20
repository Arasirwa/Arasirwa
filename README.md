    # Arasirwa William

**Data scientist.** I build models, then check that their numbers hold up.

My work covers the whole path from a messy CSV to a decision someone can act on: cleaning, exploratory analysis, hypothesis testing, modelling, and writing up what the results do and don't show. I care most about honest evaluation, which means time-based splits, no leakage, and metrics that fit the problem.

---

### Recent work

| Project | Question | Result |
|---|---|---|
| [**Apple & Google Tweet Sentiment**](https://github.com/Arasirwa/apple-google-tweet-sentiment) | Can we automatically catch negative tweets about tech products? | Fine-tuned DistilBERT with a tuned threshold: **0.82 recall** on the 7% negative class. Served in Streamlit, models on Hugging Face. |
| [**Digital Distraction, Academic Decline**](https://github.com/Arasirwa/social-media-and-academics) | Which student habits are linked to social media hurting grades? | 12 pre-specified hypothesis tests, an early-warning model with **0.969 ROC AUC** that needs no questionnaire, and 4 risk-tiered student personas. |
| [**Predicting Heart Disease**](https://github.com/Arasirwa/predicting-heart-disease) | Kaggle Playground S6E2, with 630k clinical records | Ridge-stacked CatBoost / LightGBM / XGBoost ensemble: **0.9555 CV AUC, 0.95372 public LB**. |
| [**Chicago Crash Causes**](https://github.com/Arasirwa/chicago-crash-cause-prediction) | What caused a crash, judging from the police report? | 8-class model tested on future crashes: **macro-F1 0.466, about 4× random**. Used to estimate causes for the 45% of crashes recorded as "unable to determine". |
| [**NYC Taxi Trip Duration**](https://github.com/Arasirwa/nyc-reg-project) | How long will a trip take, given pickup time and place? | LightGBM with a time-based split: **RMSLE 0.44, about 2 min median error** on unseen trips. |
| [**Aviation Accident Risk**](https://github.com/Arasirwa/aviation-accident-risk-analysis) | Which aircraft should a new aviation business buy? | EDA of **82,000+ NTSB records** from 1982 to 2022, with a [Tableau dashboard](https://public.tableau.com/app/profile/william.arasrwa/viz/complete_17512834785220/Dashboard1) and a stakeholder deck. |

### Numbers I went back and corrected

I rebuilt several earlier projects after finding that their headline scores were too good to be true:

- **Chicago crashes:** "89% accuracy" came from features that restated the answer. After removing them, the honest result is 0.466 macro-F1.
- **Tweet sentiment:** "0.87 recall" leaked augmented copies into the test set. A clean retrain measures 0.64, and threshold tuning brings it to 0.82.
- **Student habits:** one survey field predicted the target with 0.997 AUC on its own. I dropped it and built the model on behaviour only.

---

### Toolkit

- **Analysis:** Python · SQL · pandas · NumPy · Jupyter
- **Modelling:** scikit-learn · LightGBM · XGBoost · CatBoost · Optuna · PyTorch · Hugging Face Transformers
- **Communicating:** Matplotlib · seaborn · Tableau · Streamlit

I also build web apps (React, Next.js, Django, Node), so a model can leave the notebook and become something people use.

---

[arasirwawilliam22@gmail.com](mailto:arasirwawilliam22@gmail.com) · [Tableau Public](https://public.tableau.com/app/profile/william.arasrwa) · Certified in Data Science and Web Development, Moringa School

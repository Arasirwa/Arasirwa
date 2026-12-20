<p align="center">
  <img src="assets/header.svg" alt="Arasirwa William, Data Scientist and Machine Learning" width="100%"/>
</p>

<p align="center">
  <a href="mailto:arasirwawilliam22@gmail.com"><img src="https://img.shields.io/badge/Email-arasirwawilliam22%40gmail.com-4F46E5?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://github.com/Arasirwa"><img src="https://img.shields.io/badge/GitHub-Arasirwa-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"/></a>
  <a href="https://public.tableau.com/app/profile/william.arasrwa"><img src="https://img.shields.io/badge/Tableau_Public-dashboards-E97627?style=flat-square" alt="Tableau Public"/></a>
  <a href="https://huggingface.co/localhost2002"><img src="https://img.shields.io/badge/Hugging_Face-models-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face"/></a>
</p>

## About me

I'm a data scientist who works across the full analysis workflow: framing the question, cleaning messy data, testing hypotheses, building and tuning models, and explaining what the results mean for the people who need to act on them. My recent work covers NLP with transformers, statistical inference, gradient-boosted ensembles, and classification on large, imbalanced datasets. I evaluate carefully, using time-based splits, leakage checks, and metrics that fit the problem.

## Projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/apple-google-tweet-sentiment"><img src="assets/card-tweet-sentiment.svg" alt="Tweet Sentiment: 0.82 recall on negative tweets" width="100%"/></a>
<p>An NLP pipeline that flags negative tweets about Apple and Google products, from TF-IDF baselines to a fine-tuned <b>DistilBERT</b> model with a tuned decision threshold. Served in a Streamlit dashboard.</p>
<p>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"/>
<img src="https://img.shields.io/badge/Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Transformers"/>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
</p>
<p>
<a href="https://github.com/Arasirwa/apple-google-tweet-sentiment"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
<a href="https://huggingface.co/localhost2002/apple-google-tweet-sentiment-binary"><img src="https://img.shields.io/badge/Model-Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Model on Hugging Face"/></a>
</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/social-media-and-academics"><img src="assets/card-digital-distraction.svg" alt="Digital Distraction: 0.969 ROC AUC early-warning model" width="100%"/></a>
<p>How social media use and sleep relate to 705 students' academic performance. Includes 12 pre-specified hypothesis tests with Holm correction, an early-warning model that needs no questionnaire, and four risk-tiered student personas from clustering.</p>
<p>
<img src="https://img.shields.io/badge/Hypothesis_testing-0F766E?style=flat-square" alt="Hypothesis testing"/>
<img src="https://img.shields.io/badge/Logistic_regression-0F766E?style=flat-square" alt="Logistic regression"/>
<img src="https://img.shields.io/badge/Gradient_boosting-0F766E?style=flat-square" alt="Gradient boosting"/>
<img src="https://img.shields.io/badge/PCA_+_K--Means-0F766E?style=flat-square" alt="PCA and K-Means"/>
</p>
<p>
<a href="https://github.com/Arasirwa/social-media-and-academics"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/predicting-heart-disease"><img src="assets/card-heart-disease.svg" alt="Heart Disease: 0.9537 public leaderboard ROC AUC" width="100%"/></a>
<p>Kaggle Playground S6E2: predicting heart disease from 13 clinical measurements across 630k rows. Clinical feature engineering and a <b>Ridge-stacked CatBoost, LightGBM and XGBoost</b> ensemble, with 0.9555 CV ROC AUC.</p>
<p>
<img src="https://img.shields.io/badge/CatBoost-FFCC00?style=flat-square" alt="CatBoost"/>
<img src="https://img.shields.io/badge/LightGBM-02569B?style=flat-square" alt="LightGBM"/>
<img src="https://img.shields.io/badge/XGBoost-189FDD?style=flat-square" alt="XGBoost"/>
<img src="https://img.shields.io/badge/Optuna-6D28D9?style=flat-square" alt="Optuna"/>
</p>
<p>
<a href="https://github.com/Arasirwa/predicting-heart-disease"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
<a href="https://www.kaggle.com/competitions/playground-series-s6e2"><img src="https://img.shields.io/badge/Kaggle-competition-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle competition"/></a>
</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/chicago-crash-cause-prediction"><img src="assets/card-chicago-crashes.svg" alt="Chicago Crash Causes: 0.466 macro-F1" width="100%"/></a>
<p>Predicting the primary cause of Chicago traffic crashes from the police report, tested on crashes from 2024 onward. The model is then used to estimate likely causes for the 45% of crashes recorded as "unable to determine".</p>
<p>
<img src="https://img.shields.io/badge/HistGradientBoosting-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="HistGradientBoosting"/>
<img src="https://img.shields.io/badge/Time--based_split-C2410C?style=flat-square" alt="Time-based split"/>
<img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/>
</p>
<p>
<a href="https://github.com/Arasirwa/chicago-crash-cause-prediction"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
<a href="https://data.cityofchicago.org/d/85ca-t3if"><img src="https://img.shields.io/badge/Data-Chicago_portal-C2410C?style=for-the-badge" alt="Dataset"/></a>
</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/nyc-reg-project"><img src="assets/card-nyc-taxi.svg" alt="NYC Taxi Trip Duration: about 2 minutes median error" width="100%"/></a>
<p>Predicting NYC taxi trip duration from pickup time and location. Uses LightGBM with a time-based split, reaching an RMSLE of 0.44 on unseen June 2016 trips, with SHAP to explain the predictions.</p>
<p>
<img src="https://img.shields.io/badge/LightGBM-02569B?style=flat-square" alt="LightGBM"/>
<img src="https://img.shields.io/badge/SHAP-1D4ED8?style=flat-square" alt="SHAP"/>
<img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/>
</p>
<p>
<a href="https://github.com/Arasirwa/nyc-reg-project"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Arasirwa/aviation-accident-risk-analysis"><img src="assets/card-aviation-risk.svg" alt="Aviation Accident Risk: 82k+ NTSB records analysed" width="100%"/></a>
<p>Exploratory analysis of 40 years of U.S. aviation accidents (NTSB, 1982 to 2022) to find the lowest-risk aircraft for a new aviation business, turned into recommendations, an interactive dashboard and a stakeholder deck.</p>
<p>
<img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas"/>
<img src="https://img.shields.io/badge/seaborn-0E7490?style=flat-square" alt="seaborn"/>
<img src="https://img.shields.io/badge/Tableau-E97627?style=flat-square" alt="Tableau"/>
</p>
<p>
<a href="https://github.com/Arasirwa/aviation-accident-risk-analysis"><img src="https://img.shields.io/badge/Code-repository-24292F?style=for-the-badge&logo=github" alt="Code"/></a>
<a href="https://public.tableau.com/app/profile/william.arasrwa/viz/complete_17512834785220/Dashboard1"><img src="https://img.shields.io/badge/Dashboard-Tableau-E97627?style=for-the-badge" alt="Tableau dashboard"/></a>
</p>
</td>
</tr>
</table>

## Tools

**Languages and analysis**<br/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL"/>
<img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"/>
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"/>
<img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter"/>

**Machine learning**<br/>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn"/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch"/>
<img src="https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face Transformers"/>
<img src="https://img.shields.io/badge/LightGBM-02569B?style=for-the-badge" alt="LightGBM"/>
<img src="https://img.shields.io/badge/XGBoost-189FDD?style=for-the-badge" alt="XGBoost"/>
<img src="https://img.shields.io/badge/CatBoost-FFCC00?style=for-the-badge" alt="CatBoost"/>
<img src="https://img.shields.io/badge/Optuna-6D28D9?style=for-the-badge" alt="Optuna"/>

**Visualisation and delivery**<br/>
<img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge" alt="Matplotlib"/>
<img src="https://img.shields.io/badge/seaborn-0E7490?style=for-the-badge" alt="seaborn"/>
<img src="https://img.shields.io/badge/Tableau-E97627?style=for-the-badge" alt="Tableau"/>
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
<img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git"/>

**Web development**<br/>
<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React"/>
<img src="https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white" alt="Next.js"/>
<img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django"/>
<img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" alt="Node.js"/>

## Certifications

| | Certification | Issuer |
|---|---|---|
| 🎓 | **Data Science** | Moringa School |
| 🎓 | **Web Development** | Moringa School |

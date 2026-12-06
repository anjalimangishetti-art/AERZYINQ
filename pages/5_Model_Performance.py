
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

st.set_page_config(
    page_title="AERZYNQ | Model Performance",
    page_icon="📊",
    layout="wide"
)

# Theme
st.markdown("""
<style>
.stApp {
    background-color: #100D24;
    color: #F7F2FF;
}
h1, h2, h3 {
    color: #FF36C9 !important;
}
[data-testid="stMetric"] {
    background-color: #241039;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 AERZYNQ - AI Model Performance")
st.caption("Random Forest | Flight Delay Prediction")

BASE_DIR = Path(__file__).resolve().parent.parent

try:
    # Load files
    df = pd.read_csv(BASE_DIR / "data" / "flight_delays.csv")
    model = joblib.load(BASE_DIR / "delay_model.pkl")

    # Clean data
    df = df[df["cancelled"] == False].copy()
    df = df.dropna(subset=["arr_delay_min"])

    df["delayed"] = (df["arr_delay_min"] >= 15).astype(int)

    df["flight_date"] = pd.to_datetime(df["flight_date"])
    df["month"] = df["flight_date"].dt.month
    df["day_of_week"] = df["flight_date"].dt.day_of_week

    features = [
        "carrier",
        "origin",
        "dest",
        "sched_dep_hour",
        "distance_mi",
        "month",
        "day_of_week"
    ]

    X = df[features]
    y = df["delayed"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Predictions
    predictions = model.predict(X_test)

    # Metrics
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    st.subheader("📈 Model Evaluation")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Accuracy", f"{accuracy * 100:.2f}%")
    c2.metric("Precision", f"{precision * 100:.2f}%")
    c3.metric("Recall", f"{recall * 100:.2f}%")
    c4.metric("F1 Score", f"{f1 * 100:.2f}%")

    st.divider()

    # Metric comparison chart
    st.subheader("📊 Performance Metrics")

    metric_df = pd.DataFrame({
        "Metric": ["Accuracy", "Precision", "Recall", "F1 Score"],
        "Score": [
            accuracy * 100,
            precision * 100,
            recall * 100,
            f1 * 100
        ]
    })

    fig1 = px.bar(
        metric_df,
        x="Metric",
        y="Score",
        text="Score",
        color="Metric",
        title="AI Model Performance (%)"
    )

    fig1.update_layout(
        yaxis_range=[0, 100],
        plot_bgcolor="#100D24",
        paper_bgcolor="#100D24",
        font_color="#F7F2FF"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Confusion matrix
    st.subheader("🔍 Confusion Matrix")

    matrix = confusion_matrix(y_test, predictions)

    matrix_df = pd.DataFrame(
        matrix,
        index=["Actual Not Delayed", "Actual Delayed"],
        columns=["Predicted Not Delayed", "Predicted Delayed"]
    )

    fig2 = px.imshow(
        matrix,
        text_auto=True,
        x=["Predicted Not Delayed", "Predicted Delayed"],
        y=["Actual Not Delayed", "Actual Delayed"],
        color_continuous_scale="Purples",
        title="Actual vs Predicted Flight Status"
    )

    fig2.update_layout(
        paper_bgcolor="#100D24",
        font_color="#F7F2FF"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(matrix_df, use_container_width=True)

    # Actual vs predicted
    st.subheader("✈️ Actual vs Predicted Results")

    result_df = pd.DataFrame({
        "Actual Status": y_test.map({
            0: "Not Delayed",
            1: "Delayed"
        }).values,
        "Predicted Status": pd.Series(predictions).map({
            0: "Not Delayed",
            1: "Delayed"
        }).values
    })

    result_df["Result"] = (
        result_df["Actual Status"] ==
        result_df["Predicted Status"]
    ).map({
        True: "Correct",
        False: "Incorrect"
    })

    st.dataframe(
        result_df.head(20),
        hide_index=True,
        use_container_width=True
    )

    # Classification report
    st.subheader("📋 Classification Report")

    report = classification_report(
        y_test,
        predictions,
        target_names=["Not Delayed", "Delayed"],
        output_dict=True,
        zero_division=0
    )

    st.dataframe(
        pd.DataFrame(report).transpose(),
        use_container_width=True
    )

    # Dataset information
    st.subheader("📁 Dataset Information")

    c1, c2, c3 = st.columns(3)

    c1.metric("Training Records", len(X_train))
    c2.metric("Testing Records", len(X_test))
    c3.metric("Total Records", len(df))

    st.info(
        "This model uses a synthetic practice dataset, not actual "
        "airline records. These evaluation results do not establish "
        "real-world flight prediction performance."
    )

except FileNotFoundError:
    st.error(
        "Model or dataset not found. Check delay_model.pkl "
        "and data/flight_delays.csv."
    )

except Exception as error:
    st.error(f"Could not load model performance: {error}")

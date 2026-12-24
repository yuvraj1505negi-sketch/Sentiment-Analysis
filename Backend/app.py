import streamlit as st

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="ReviewSense - Sentiment Analysis",
    page_icon="📊",
    layout="centered"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>
    .title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        color: #2563EB;
    }

    .subtitle {
        text-align: center;
        font-size: 17px;
        color: gray;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="title">ReviewSense</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Amazon Product Review Sentiment Analysis</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------
# REVIEW INPUT
# --------------------------------

st.header("Analyze Product Reviews")

st.write(
    "Enter an Amazon product review below to identify its sentiment."
)

review = st.text_area(
    "Enter your review:",
    placeholder="Example: The product quality is excellent. I really love it!",
    height=150,
    key="review_input"
)

# --------------------------------
# SENTIMENT ANALYSIS
# --------------------------------

if st.button("Analyze Sentiment", use_container_width=True):

    if not review.strip():

        st.warning("Please enter a product review first.")

    else:

        try:
            with st.spinner("Loading model and analyzing review..."):

                # Import and load prediction module only when needed
                from src.predict import predict_sentiment

                result = predict_sentiment(review)

            sentiment = str(result).strip().lower()

            st.subheader("Analysis Result")

            if "positive" in sentiment:

                st.success("😊 Positive Sentiment")

                st.write(
                    "The review expresses a positive opinion about the product."
                )

            elif "negative" in sentiment:

                st.error("😞 Negative Sentiment")

                st.write(
                    "The review expresses a negative opinion about the product."
                )

            elif "neutral" in sentiment:

                st.info("😐 Neutral Sentiment")

                st.write(
                    "The review expresses a neutral opinion about the product."
                )

            else:

                st.warning(
                    f"Model returned: {result}. "
                    "The sentiment label mapping needs to be checked."
                )

        except Exception as e:

            st.error("Unable to perform sentiment analysis.")

            st.exception(e)

# --------------------------------
# EXAMPLE REVIEWS
# --------------------------------

st.divider()

st.header("Example Reviews")

examples = [
    "Amazing product! Excellent quality and fast delivery.",
    "Very poor quality. The product stopped working.",
    "The product is okay. Nothing special."
]

for index, example in enumerate(examples):

    if st.button(example, use_container_width=True, key=f"example_{index}"):

        st.session_state["review_input"] = example
        st.rerun()

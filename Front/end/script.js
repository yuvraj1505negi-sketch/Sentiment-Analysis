/* =========================================================
   AMAZON REVIEW SENTIMENT ANALYSIS
   Frontend JavaScript
========================================================= */


/* =========================================================
   GET ELEMENTS
========================================================= */

const reviewInput =
    document.getElementById("reviewInput");

const characterCount =
    document.getElementById("characterCount");

const analyzeButton =
    document.getElementById("analyzeButton");

const clearButton =
    document.getElementById("clearButton");

const emptyResult =
    document.getElementById("emptyResult");

const predictionResult =
    document.getElementById("predictionResult");

const sentimentIcon =
    document.getElementById("sentimentIcon");

const sentimentText =
    document.getElementById("sentimentText");

const sentimentDescription =
    document.getElementById("sentimentDescription");

const confidenceText =
    document.getElementById("confidenceText");

const confidenceProgress =
    document.getElementById("confidenceProgress");


/* =========================================================
   CHARACTER COUNTER
========================================================= */

reviewInput.addEventListener(
    "input",
    function () {

        characterCount.textContent =
            reviewInput.value.length;

    }
);


/* =========================================================
   ANALYZE BUTTON
========================================================= */

analyzeButton.addEventListener(
    "click",
    analyzeReview
);


/* =========================================================
   CLEAR BUTTON
========================================================= */

clearButton.addEventListener(
    "click",
    clearReview
);


/* =========================================================
   ANALYZE REVIEW
========================================================= */

function analyzeReview() {

    const review =
        reviewInput.value.trim();


    /* Empty review validation */

    if (review.length === 0) {

        showMessage(
            "Please enter an Amazon product review first."
        );

        reviewInput.focus();

        return;
    }


    /* Loading state */

    analyzeButton.classList.add("loading");

    analyzeButton.innerHTML =
        "⏳ Analyzing Review...";


    /*
        Small delay to make the interface
        feel like an ML prediction process.
    */

    setTimeout(function () {

        const result =
            demoPrediction(review);


        displayPrediction(result);


        analyzeButton.classList.remove("loading");

        analyzeButton.innerHTML =
            "<span>🔍</span> Analyze Sentiment";

    }, 600);

}


/* =========================================================
   DEMO PREDICTION
========================================================= */

/*
    IMPORTANT:

    This function is only a FRONTEND DEMO.

    It does NOT replace your trained ML model.

    Your actual project should send the review to
    your Python backend / Streamlit application,
    where preprocessing + TF-IDF + ML model prediction
    will happen.
*/

function demoPrediction(review) {

    const text =
        review.toLowerCase();


    const positiveWords = [

        "good",
        "great",
        "excellent",
        "amazing",
        "awesome",
        "love",
        "loved",
        "perfect",
        "happy",
        "best",
        "wonderful",
        "fantastic",
        "satisfied",
        "useful",
        "nice",
        "easy",
        "worth",
        "recommend",
        "recommended",
        "quality",
        "impressive"

    ];


    const negativeWords = [

        "bad",
        "poor",
        "worst",
        "terrible",
        "awful",
        "hate",
        "hated",
        "broken",
        "disappointed",
        "disappointing",
        "waste",
        "useless",
        "problem",
        "defective",
        "slow",
        "difficult",
        "return",
        "refund",
        "damage",
        "damaged",
        "dislike"

    ];


    let positiveScore = 0;

    let negativeScore = 0;


    /* Count positive words */

    positiveWords.forEach(
        function (word) {

            if (text.includes(word)) {

                positiveScore++;

            }

        }
    );


    /* Count negative words */

    negativeWords.forEach(
        function (word) {

            if (text.includes(word)) {

                negativeScore++;

            }

        }
    );


    let sentiment;

    let icon;

    let description;

    let confidence;


    /* Positive */

    if (positiveScore > negativeScore) {

        sentiment = "positive";

        icon = "😊";

        description =
            "The review expresses a positive opinion about the product.";

        confidence =
            calculateConfidence(
                positiveScore,
                negativeScore
            );

    }


    /* Negative */

    else if (negativeScore > positiveScore) {

        sentiment = "negative";

        icon = "😞";

        description =
            "The review expresses a negative opinion about the product.";

        confidence =
            calculateConfidence(
                negativeScore,
                positiveScore
            );

    }


    /* Neutral */

    else {

        sentiment = "neutral";

        icon = "😐";

        description =
            "The review appears to express a neutral opinion about the product.";

        confidence = 72;

    }


    return {

        sentiment: sentiment,

        icon: icon,

        description: description,

        confidence: confidence

    };

}


/* =========================================================
   CONFIDENCE CALCULATION
========================================================= */

function calculateConfidence(
    mainScore,
    otherScore
) {

    const difference =
        mainScore - otherScore;


    let confidence =
        70 + (difference * 6);


    if (confidence > 96) {

        confidence = 96;

    }


    if (confidence < 70) {

        confidence = 70;

    }


    return confidence;

}


/* =========================================================
   DISPLAY PREDICTION
========================================================= */

function displayPrediction(result) {

    /* Hide empty state */

    emptyResult.classList.add(
        "hidden"
    );


    /* Show prediction */

    predictionResult.classList.remove(
        "hidden"
    );


    /* Remove previous classes */

    predictionResult.classList.remove(
        "positive",
        "negative",
        "neutral"
    );


    /* Add current sentiment */

    predictionResult.classList.add(
        result.sentiment
    );


    /* Update icon */

    sentimentIcon.textContent =
        result.icon;


    /* Update sentiment */

    sentimentText.textContent =
        capitalize(
            result.sentiment
        );


    /* Update description */

    sentimentDescription.textContent =
        result.description;


    /* Update confidence */

    confidenceText.textContent =
        result.confidence + "%";


    confidenceProgress.style.width =
        result.confidence + "%";


    /* Scroll result into view on mobile */

    if (window.innerWidth <= 750) {

        predictionResult.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    }

}


/* =========================================================
   CLEAR REVIEW
========================================================= */

function clearReview() {

    reviewInput.value = "";

    characterCount.textContent =
        "0";


    emptyResult.classList.remove(
        "hidden"
    );


    predictionResult.classList.add(
        "hidden"
    );


    predictionResult.classList.remove(
        "positive",
        "negative",
        "neutral"
    );


    confidenceProgress.style.width =
        "0%";


    confidenceText.textContent =
        "--";


    reviewInput.focus();

}


/* =========================================================
   EXAMPLE REVIEWS
========================================================= */

const exampleCards =
    document.querySelectorAll(
        ".example-card"
    );


exampleCards.forEach(
    function (card) {

        card.addEventListener(
            "click",
            function () {

                const example =
                    card.getAttribute(
                        "data-example"
                    );


                reviewInput.value =
                    example;


                characterCount.textContent =
                    example.length;


                document
                    .getElementById("analyze")
                    .scrollIntoView({
                        behavior: "smooth"
                    });


                /*
                    Automatically analyze
                    the selected example.
                */

                setTimeout(
                    function () {

                        analyzeReview();

                    },
                    500
                );

            }
        );

    }
);


/* =========================================================
   HELPER: CAPITALIZE
========================================================= */

function capitalize(text) {

    return text
        .charAt(0)
        .toUpperCase()
        + text.slice(1);

}


/* =========================================================
   MESSAGE
========================================================= */

function showMessage(message) {

    alert(message);

}
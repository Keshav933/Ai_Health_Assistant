let allSymptoms = [];
let selectedSymptoms = [];

fetch("/symptoms")
    .then(response => response.json())
    .then(data => {
        allSymptoms = data.symptoms;
    });

const search = document.getElementById("search");
const suggestions = document.getElementById("suggestions");
const selectedDiv = document.getElementById("selectedSymptoms");
const hiddenInput = document.getElementById("symptomsInput");

search.addEventListener("keyup", function () {

    suggestions.innerHTML = "";

    const value = this.value.toLowerCase();

    if (value.length === 0) return;

    const filtered = allSymptoms.filter(symptom =>
        symptom.includes(value)
    );

    filtered.slice(0, 10).forEach(symptom => {

        const item = document.createElement("button");

        item.type = "button";

        item.className =
            "list-group-item list-group-item-action";

        item.innerText = symptom;

        item.onclick = () => addSymptom(symptom);

        suggestions.appendChild(item);

    });

});

function addSymptom(symptom) {

    if (selectedSymptoms.includes(symptom))
        return;

    selectedSymptoms.push(symptom);

    renderSymptoms();

}

function removeSymptom(symptom) {

    selectedSymptoms =
        selectedSymptoms.filter(s => s !== symptom);

    renderSymptoms();

}

function renderSymptoms() {

    selectedDiv.innerHTML = "";

    selectedSymptoms.forEach(symptom => {

        const badge = document.createElement("span");

        badge.className =
            "badge bg-primary m-1 p-2";

        badge.innerHTML =
            symptom +
            ' <span style="cursor:pointer;" onclick="removeSymptom(\'' +
            symptom +
            '\')">&times;</span>';

        selectedDiv.appendChild(badge);

    });

    hiddenInput.value =
        selectedSymptoms.join(",");

}

// Loading animation

document.addEventListener("DOMContentLoaded", function(){

    const form = document.querySelector("form");

    if(form){

        form.addEventListener("submit", function(){

            document.getElementById("loading-overlay").style.display = "flex";

            const button = form.querySelector("button");

            button.disabled = true;

            button.innerHTML =

            '<span class="spinner-border spinner-border-sm"></span> Predicting...';

        });

    }

});
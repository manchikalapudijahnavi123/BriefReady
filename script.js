const analyseButton = document.getElementById("analyseBtn");

analyseButton.addEventListener("click", async function () {

    const projectText = document.getElementById("projectInput").value.trim();

    const resultsSection = document.getElementById("resultsSection");
    const analysisResults = document.getElementById("analysisResults");

    // 1. Validate input
    if (!projectText) {
        alert("Please enter your project description first!");
        return;
    }

    // 2. Show loading state
    analyseButton.textContent = "Analysing...";
    analyseButton.disabled = true;

    // Clear previous results
    analysisResults.innerHTML = "";
    resultsSection.style.display = "none";

    try {

        // 3. Send project description to Flask backend
        const response = await fetch("http://127.0.0.1:5000/analyse", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                project_text: projectText
            })

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Something went wrong.");
        }

        // 4. Helper function to create result cards
        function createCard(title, items) {

            const card = document.createElement("div");
            card.className = "result-card";

            const heading = document.createElement("h3");
            heading.textContent = title;

            card.appendChild(heading);

            if (!items || items.length === 0) {

                const message = document.createElement("p");
                message.textContent = "No items identified.";

                card.appendChild(message);

            } else {

                const list = document.createElement("ul");

                items.forEach(item => {

                    const listItem = document.createElement("li");

                    if (typeof item === "string") {

                        listItem.textContent = item;

                    } else {

                        listItem.textContent =
                            item.requirement || item.category || "Information";

                        if (item.evidence) {

                            const evidence = document.createElement("p");
                            evidence.textContent = "Evidence: " + item.evidence;

                            listItem.appendChild(evidence);

                        }

                        if (item.reason) {

                            const reason = document.createElement("p");
                            reason.textContent = "Reason: " + item.reason;

                            listItem.appendChild(reason);

                        }

                        if (item.message) {

                            const message = document.createElement("p");
                            message.textContent = item.message;

                            listItem.appendChild(message);

                        }

                    }

                    list.appendChild(listItem);

                });

                card.appendChild(list);

            }

            analysisResults.appendChild(card);

        }

        // 5. Display confirmed requirements
        createCard(
            "✓ Confirmed Requirements",
            result.confirmed
        );

        // 6. Display unclear requirements
        createCard(
            "? Unclear Requirements",
            result.unclear
        );

        // 7. Display missing information
        createCard(
            "+ Missing Information",
            result.missing
        );

        // 8. Display client clarification questions
        createCard(
            "✦ Client Clarification Questions",
            result.clarification_questions
        );

        // 9. Generate structured editable project brief
        const brief = result.project_brief;

        const briefCard = document.createElement("div");
        briefCard.className = "result-card project-brief";

        const briefHeading = document.createElement("h3");
        briefHeading.textContent = "Your Generated Project Brief";

        const briefDescription = document.createElement("p");
        briefDescription.textContent =
            "Review and edit the generated brief before sharing it with your client.";

        // Editable textarea
        const briefEditor = document.createElement("textarea");

        briefEditor.id = "briefEditor";
        briefEditor.className = "brief-editor";

        // Format project brief
        let briefText = "";

        briefText += "====================================\n";
        briefText += "             PROJECT BRIEF\n";
        briefText += "====================================\n\n";

        // Project overview
        briefText += "1. PROJECT OVERVIEW\n";
        briefText += "------------------------------------\n";
        briefText += brief["Project Overview"] + "\n\n";

        // Required features
        briefText += "2. REQUIRED FEATURES\n";
        briefText += "------------------------------------\n";

        if (brief["Required Features"] &&
            brief["Required Features"].length > 0) {

            brief["Required Features"].forEach((feature, index) => {

                briefText += `${index + 1}. ${feature}\n`;

            });

        } else {

            briefText += "To be confirmed\n";

        }

        // Target audience
        briefText += "\n3. TARGET AUDIENCE\n";
        briefText += "------------------------------------\n";
        briefText += brief["Target Audience"] + "\n";

        // Unclear requirements
        briefText += "\n4. UNCLEAR REQUIREMENTS\n";
        briefText += "------------------------------------\n";

        if (brief["Unclear Requirements"] &&
            brief["Unclear Requirements"].length > 0) {

            brief["Unclear Requirements"].forEach(item => {

                briefText += "- " + item + "\n";

            });

        } else {

            briefText += "None identified\n";

        }

        // Project details
        briefText += "\n5. PROJECT DETAILS\n";
        briefText += "------------------------------------\n";

        briefText += "Budget: " + brief["Budget"] + "\n";
        briefText += "Deadline: " + brief["Deadline"] + "\n";
        briefText += "Design Preferences: " +
            brief["Design Preferences"] + "\n";

        briefText += "Maintenance: " +
            brief["Maintenance"] + "\n";

        // Pending information
        briefText += "\n6. PENDING INFORMATION\n";
        briefText += "------------------------------------\n";

        if (brief["Pending Information"] &&
            brief["Pending Information"].length > 0) {

            brief["Pending Information"].forEach(item => {

                briefText += "- " + item + "\n";

            });

        } else {

            briefText += "No pending information\n";

        }

        // Project status
        briefText += "\n7. PROJECT STATUS\n";
        briefText += "------------------------------------\n";

        briefText += brief["Project Status"] + "\n";

        // Put formatted text into editor
        briefEditor.value = briefText;

        // 10. Create copy button
        const copyButton = document.createElement("button");

        copyButton.textContent = "Copy Project Brief";
        copyButton.className = "copy-button";

        copyButton.addEventListener("click", async function () {

            try {

                await navigator.clipboard.writeText(
                    briefEditor.value
                );

                copyButton.textContent = "Copied Successfully! ✓";

                setTimeout(() => {

                    copyButton.textContent = "Copy Project Brief";

                }, 2000);

            } catch (error) {

                alert(
                    "Unable to copy automatically. Please select and copy the text manually."
                );

            }

        });

        // Add brief elements
        briefCard.appendChild(briefHeading);
        briefCard.appendChild(briefDescription);
        briefCard.appendChild(briefEditor);
        briefCard.appendChild(copyButton);

        analysisResults.appendChild(briefCard);

        // 11. Display results
        resultsSection.style.display = "block";

        resultsSection.scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {

        alert("Error: " + error.message);

        console.error("BriefReady Error:", error);

    } finally {

        // 12. Restore analyse button
        analyseButton.textContent = "Analyse Requirements →";
        analyseButton.disabled = false;

    }

});
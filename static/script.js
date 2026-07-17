async function reviewCode() {

    const code =
        document.getElementById("code").value;

    if (code.trim() === "") {

        alert("Please enter code");

        return;
    }

    document.getElementById("output").innerText =
        "Analyzing code...";

    try {

        const response =
            await fetch("/review", {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    code: code
                })
            });

        const data =
            await response.json();

        document.getElementById(
            "output"
        ).innerText =
            data.result;

    }
    catch (error) {

        document.getElementById(
            "output"
        ).innerText =
            "Server Error";
    }
}
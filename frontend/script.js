document.getElementById("resumeForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const formData = new FormData();
  const resumeFile = document.getElementById("resumeFile").files[0];
  const jobUrl = document.getElementById("jobUrl").value;

  formData.append("file", resumeFile);
  formData.append("job_url", jobUrl);

  const atsScoreEl = document.getElementById("atsScore");
  const downloadLinkEl = document.getElementById("downloadLink");

  atsScoreEl.textContent = "";
  downloadLinkEl.style.display = "none";

  try {
    const response = await fetch("http://127.0.0.1:8000/generate_resume", {
      method: "POST",
      body: formData
    });

    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    // Get ATS score from header (if included)
    const atsScore = response.headers.get("X-ATS-Score") || "N/A";
    atsScoreEl.textContent = atsScore;

    // Download PDF
    const blob = await response.blob();
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "Tailored_Resume.pdf";
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.URL.revokeObjectURL(url);

  } catch (error) {
    alert("Error generating resume: " + error);
  }
});

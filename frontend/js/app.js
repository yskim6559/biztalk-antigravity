// 배포 환경(Vercel) 전환 시 실제 백엔드 URL로 변경
const API_BASE = "http://localhost:8000";

const targetButtons = document.querySelectorAll(".target-btn");
const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const convertBtn = document.getElementById("convertBtn");
const copyBtn = document.getElementById("copyBtn");
const loadingIndicator = document.getElementById("loadingIndicator");
const statusMessage = document.getElementById("statusMessage");
const copyFeedback = document.getElementById("copyFeedback");

let copyTimerId = null;

function showStatus(message) {
  statusMessage.textContent = message;
  statusMessage.hidden = false;
}

function clearStatus() {
  statusMessage.textContent = "";
  statusMessage.hidden = true;
}

function setLoading(isLoading) {
  loadingIndicator.hidden = !isLoading;
  convertBtn.disabled = isLoading;
  convertBtn.textContent = isLoading ? "변환 중..." : "변환하기";
}

function clearCopyFeedback() {
  if (copyTimerId !== null) {
    clearTimeout(copyTimerId);
    copyTimerId = null;
  }
  copyFeedback.textContent = "";
  copyBtn.classList.remove("copied");
  copyBtn.textContent = "복사하기";
}

targetButtons.forEach((button) => {
  button.addEventListener("click", () => {
    targetButtons.forEach((btn) => {
      btn.classList.remove("active");
      btn.setAttribute("aria-pressed", "false");
    });
    button.classList.add("active");
    button.setAttribute("aria-pressed", "true");
    clearStatus();
  });
});

inputText.addEventListener("input", () => {
  if (!statusMessage.hidden && inputText.value.trim()) {
    clearStatus();
  }
});

async function convertTone() {
  const text = inputText.value.trim();
  const target = document.querySelector(".target-btn.active")?.dataset.target;

  if (!text || !target) {
    showStatus("내용을 입력하고 수신 대상을 선택해주세요.");
    if (!text) {
      inputText.focus();
    }
    return;
  }

  clearStatus();
  clearCopyFeedback();
  setLoading(true);

  try {
    const response = await fetch(`${API_BASE}/api/convert`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, target_audience: target }),
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
      const errorDetail =
        typeof data.detail === "string"
          ? data.detail
          : "변환 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요.";
      showStatus(errorDetail);
      return;
    }

    outputText.value = data.converted_text ?? "";
    copyBtn.disabled = !outputText.value;
  } catch (error) {
    showStatus("서버에 연결할 수 없습니다. 백엔드 실행 상태를 확인해주세요.");
  } finally {
    setLoading(false);
  }
}

async function copyResult() {
  const text = outputText.value;
  if (!text) {
    return;
  }

  let copied = false;

  if (navigator.clipboard && window.isSecureContext) {
    try {
      await navigator.clipboard.writeText(text);
      copied = true;
    } catch (error) {
      copied = false;
    }
  }

  if (!copied) {
    try {
      outputText.focus();
      outputText.select();
      outputText.setSelectionRange(0, text.length);
      copied = document.execCommand("copy");
      window.getSelection()?.removeAllRanges();
    } catch (error) {
      copied = false;
    }
  }

  if (!copied) {
    showStatus("복사에 실패했습니다. 결과 텍스트를 직접 선택해 복사해주세요.");
    return;
  }

  clearStatus();
  clearCopyFeedback();
  copyFeedback.textContent = "클립보드에 복사되었습니다.";
  copyBtn.classList.add("copied");
  copyBtn.textContent = "복사됨";

  copyTimerId = setTimeout(() => {
    clearCopyFeedback();
  }, 2000);
}

convertBtn.addEventListener("click", convertTone);
copyBtn.addEventListener("click", copyResult);

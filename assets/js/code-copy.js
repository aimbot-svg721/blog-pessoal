document.addEventListener("click", async (event) => {
  const button = event.target.closest("[data-copy-code]");
  if (!button) return;

  const block = button.closest(".code-block");
  const code = block?.querySelector("pre code");
  if (!code) return;

  const original = button.dataset.copyLabel || button.textContent;
  const copied = button.dataset.copiedLabel || "Copied";
  const failed = button.dataset.failedLabel || "Copy failed";

  try {
    await navigator.clipboard.writeText(code.textContent || "");
    button.textContent = copied;
    button.dataset.copyState = "copied";
  } catch {
    button.textContent = failed;
    button.dataset.copyState = "failed";
  }

  window.setTimeout(() => {
    button.textContent = original;
    delete button.dataset.copyState;
  }, 1800);
});

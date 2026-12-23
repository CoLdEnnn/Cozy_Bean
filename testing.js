document.addEventListener("DOMContentLoaded", () => {
  function showDelayedResult(buttonId, areaId, message, delay) {
    const button = document.getElementById(buttonId);
    const area = document.getElementById(areaId);

    button.addEventListener("click", () => {
      area.textContent = "Loading...";
      window.setTimeout(() => {
        const result = document.createElement("span");
        result.id = areaId.replace("-area", "-result");
        result.textContent = message;
        area.replaceChildren(result);
      }, delay);
    });
  }

  showDelayedResult("implicit-trigger", "implicit-area", "Implicit wait: element appeared!", 1500);
  showDelayedResult("explicit-trigger", "explicit-area", "Explicit wait: condition is now true!", 2000);
  showDelayedResult("fluent-trigger", "fluent-area", "Fluent wait: element appeared after polling!", 2500);

  const card = document.getElementById("action-card");
  card.addEventListener("mouseenter", () => {
    card.classList.add("is-hovered");
    document.getElementById("hover-result").textContent = "Hover detected";
  });
  card.addEventListener("mouseleave", () => card.classList.remove("is-hovered"));

  card.addEventListener("dblclick", () => {
    document.getElementById("double-result").textContent = "Double-click detected";
  });

  card.addEventListener("contextmenu", (event) => {
    event.preventDefault();
    document.getElementById("context-result").textContent = "Right-click detected";
  });
});
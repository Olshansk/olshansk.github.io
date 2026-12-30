const picker = document.querySelector(".tix-more");
const input = picker.querySelector("input");

picker.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    picker.open = false;
    picker.querySelector("summary").focus();
  }
});

if (input) {
  const actions = [...picker.querySelectorAll("[data-term]")];
  const empty = picker.querySelector('[role="status"]');
  const filter = () => {
    const query = input.value.trim().toLowerCase();
    actions.forEach((link) => {
      link.hidden = !link.dataset.term.includes(query);
    });
    empty.hidden = actions.some((link) => !link.hidden);
  };

  input.hidden = false;
  input.addEventListener("input", filter);
  empty.querySelector("button").addEventListener("click", () => {
    input.value = "";
    filter();
    input.focus();
  });
}

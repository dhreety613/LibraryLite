window.onload = function() {
  const cover = document.getElementById("book-cover");
  const inner = document.getElementById("book-inner");

  // Delay before opening book
  setTimeout(() => {
    cover.style.transform = "rotateY(-180deg)";
    setTimeout(() => {
      cover.style.display = "none";
      inner.classList.remove("hidden");
    }, 2000);
  }, 1000);
};

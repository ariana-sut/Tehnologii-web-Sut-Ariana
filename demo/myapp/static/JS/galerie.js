const mainImage = document.getElementById("carousel-image");
if (mainImage) {
  const images = (mainImage.dataset.images || mainImage.src)
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);

  images.forEach((src) => {
    const img = new Image();
    img.src = src;
  });

  let currentIndex = 0;
  if (images.length > 1) {
    setInterval(() => {
      currentIndex = (currentIndex + 1) % images.length;
      mainImage.classList.add("is-changing");
      setTimeout(() => {
        mainImage.src = images[currentIndex];
        mainImage.classList.remove("is-changing");
      }, 400);
    }, 4000);
  }
}

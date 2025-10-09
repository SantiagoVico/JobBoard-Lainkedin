let lastScrollTop = window.pageYOffset || document.documentElement.scrollTop;
let b_Should_Hide = false;
const searchBar = document.querySelector('.search-bar');

window.addEventListener(
  'scroll',
  function handleScroll() {
    const scrollTopPosition =
      window.pageYOffset || document.documentElement.scrollTop;

    if (scrollTopPosition > lastScrollTop)
      b_Should_Hide = true;
    else if (scrollTopPosition < lastScrollTop)
        b_Should_Hide = false;
    lastScrollTop =
      scrollTopPosition <= 0 ? 0 : scrollTopPosition;
      searchBar.style.top = b_Should_Hide ? '-5vh' : '5vh';
  },
  false,
);

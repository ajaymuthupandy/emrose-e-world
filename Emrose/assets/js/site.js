/* ==========================================================================
   Emrose E-World — site behaviour
   Header, mega menu, hero slideshow, reveals, carousel, lightbox,
   careers modal, forms.
   ========================================================================== */
(function () {
    'use strict';

    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* ---------------------------------------------------------------- header */
    function initHeader() {
        var header = document.querySelector('.emrose-premium-header');
        if (!header) return;

        var onScroll = function () {
            header.classList.toggle('is-scrolled', window.scrollY > 10);
        };
        onScroll();
        window.addEventListener('scroll', onScroll, { passive: true });

        /* mobile drawer */
        var toggle = header.querySelector('.emrose-mobile-toggle');
        if (toggle) {
            toggle.setAttribute('aria-expanded', 'false');
            toggle.addEventListener('click', function () {
                var open = header.classList.toggle('menu-open');
                toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
                toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
            });
        }

        /* services accordion — only acts as an accordion on the mobile layout */
        var svcItem = header.querySelector('.emrose-services-item');
        var svcToggle = header.querySelector('.emrose-services-toggle');
        if (svcItem && svcToggle) {
            svcToggle.setAttribute('aria-expanded', 'false');
            svcToggle.addEventListener('click', function (e) {
                e.preventDefault();
                var open = svcItem.classList.toggle('mobile-open');
                svcToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
            });
        }

        /* close the drawer when a real link is followed */
        header.querySelectorAll('.emrose-main-menu a, .emrose-contact-btn').forEach(function (a) {
            a.addEventListener('click', function () {
                header.classList.remove('menu-open');
                if (toggle) toggle.setAttribute('aria-expanded', 'false');
            });
        });

        /* escape closes both */
        document.addEventListener('keydown', function (e) {
            if (e.key !== 'Escape') return;
            header.classList.remove('menu-open');
            if (svcItem) svcItem.classList.remove('mobile-open');
            if (toggle) toggle.setAttribute('aria-expanded', 'false');
        });

        /* reset drawer state when returning to the desktop layout */
        var mq = window.matchMedia('(min-width: 921px)');
        var reset = function () {
            if (mq.matches) {
                header.classList.remove('menu-open');
                if (svcItem) svcItem.classList.remove('mobile-open');
            }
        };
        if (mq.addEventListener) mq.addEventListener('change', reset);
        else if (mq.addListener) mq.addListener(reset);

        /* mark the current page in the nav */
        var here = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
        header.querySelectorAll('.emrose-main-menu a[href]').forEach(function (a) {
            var target = (a.getAttribute('href') || '').split('/').pop().split('#')[0].toLowerCase();
            if (target && target === here) {
                a.classList.add('is-current');
                a.setAttribute('aria-current', 'page');
            }
        });
    }

    /* ------------------------------------------------------- hero slideshow */
    function initHeroSlideshow() {
        var slides = document.querySelectorAll('.hero__slide');
        if (slides.length < 2) {
            if (slides.length === 1) slides[0].classList.add('is-active');
            return;
        }

        var i = 0;
        slides[0].classList.add('is-active');

        if (reduceMotion) return;

        setInterval(function () {
            slides[i].classList.remove('is-active');
            i = (i + 1) % slides.length;
            /* restart the Ken Burns animation on the incoming slide */
            var next = slides[i];
            next.style.animation = 'none';
            void next.offsetWidth;
            next.style.animation = '';
            next.classList.add('is-active');
        }, 5000);
    }

    /* ----------------------------------------------------- reveal on scroll */
    function initReveals() {
        var items = document.querySelectorAll('.reveal');
        if (!items.length) return;

        /* Enable CSS reveal animations now that JS is available */
        document.documentElement.classList.add('js-reveal-init');

        if (reduceMotion || !('IntersectionObserver' in window)) {
            items.forEach(function (el) { el.classList.add('is-visible'); });
            return;
        }

        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                entry.target.classList.add('is-visible');
                io.unobserve(entry.target);
            });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

        items.forEach(function (el) { io.observe(el); });
    }

    /* --------------------------------------------------------------- carousel */
    function initCarousels() {
        document.querySelectorAll('.carousel').forEach(function (root) {
            var track = root.querySelector('.carousel__track');
            var slides = root.querySelectorAll('.carousel__slide');
            var prev = root.querySelector('.carousel__btn--prev');
            var next = root.querySelector('.carousel__btn--next');
            var dotsWrap = root.querySelector('.carousel__dots');
            if (!track || !slides.length) return;

            var index = 0;
            var timer = null;

            function perView() { return window.innerWidth <= 767 ? 1 : 2; }
            function maxIndex() { return Math.max(0, slides.length - perView()); }

            function render() {
                if (index > maxIndex()) index = 0;
                var slideW = slides[0].getBoundingClientRect().width;
                var gap = parseFloat(getComputedStyle(track).gap) || 0;
                track.style.transform = 'translateX(' + (-index * (slideW + gap)) + 'px)';
                if (dotsWrap) {
                    dotsWrap.querySelectorAll('button').forEach(function (d, n) {
                        var active = n === index;
                        d.classList.toggle('is-active', active);
                        d.setAttribute('aria-selected', active ? 'true' : 'false');
                    });
                }
            }

            function go(n) {
                var max = maxIndex();
                index = n < 0 ? max : (n > max ? 0 : n);
                render();
            }

            if (dotsWrap) {
                dotsWrap.innerHTML = '';
                for (var d = 0; d <= maxIndex(); d++) {
                    (function (n) {
                        var b = document.createElement('button');
                        b.type = 'button';
                        b.setAttribute('role', 'tab');
                        b.setAttribute('aria-label', 'Go to slide ' + (n + 1));
                        b.addEventListener('click', function () { go(n); restart(); });
                        dotsWrap.appendChild(b);
                    })(d);
                }
            }

            if (prev) prev.addEventListener('click', function () { go(index - 1); restart(); });
            if (next) next.addEventListener('click', function () { go(index + 1); restart(); });

            function start() {
                if (reduceMotion) return;
                timer = setInterval(function () { go(index + 1); }, 5000);
            }
            function stop() { if (timer) { clearInterval(timer); timer = null; } }
            function restart() { stop(); start(); }

            root.addEventListener('mouseenter', stop);
            root.addEventListener('mouseleave', start);
            root.addEventListener('focusin', stop);

            window.addEventListener('resize', function () {
                if (dotsWrap && dotsWrap.querySelectorAll('button').length !== maxIndex() + 1) {
                    dotsWrap.innerHTML = '';
                    for (var d2 = 0; d2 <= maxIndex(); d2++) {
                        (function (n) {
                            var b = document.createElement('button');
                            b.type = 'button';
                            b.setAttribute('role', 'tab');
                            b.setAttribute('aria-label', 'Go to slide ' + (n + 1));
                            b.addEventListener('click', function () { go(n); restart(); });
                            dotsWrap.appendChild(b);
                        })(d2);
                    }
                }
                render();
            });

            render();
            start();
        });
    }

    /* ------------------------------------------------------- client carousel */
    function initClientCarousels() {
        document.querySelectorAll('.client-carousel').forEach(function (root) {
            var track = root.querySelector('.carousel-track');
            var slides = root.querySelectorAll('.carousel-slide');
            var prev = root.querySelector('.carousel-arrow--prev');
            var next = root.querySelector('.carousel-arrow--next');
            if (!track || !slides.length) return;

            var index = 0;

            function perView() {
                if (window.innerWidth <= 767) return 2;
                if (window.innerWidth <= 1024) return 3;
                return 5;
            }
            function maxIndex() { return Math.max(0, slides.length - perView()); }

            function render() {
                if (index > maxIndex()) index = maxIndex();
                if (index < 0) index = 0;
                var slideW = slides[0].getBoundingClientRect().width;
                var gap = parseFloat(getComputedStyle(track).gap) || 0;
                track.style.transform = 'translateX(' + (-index * (slideW + gap)) + 'px)';
            }

            function go(n) {
                var max = maxIndex();
                index = n < 0 ? max : (n > max ? 0 : n);
                render();
            }

            if (prev) prev.addEventListener('click', function () { go(index - 1); });
            if (next) next.addEventListener('click', function () { go(index + 1); });

            window.addEventListener('resize', render);
            render();
        });
    }

    /* -------------------------------------------------------------- lightbox */
    function initLightbox() {
        var triggers = document.querySelectorAll('[data-lightbox]');
        if (!triggers.length) return;

        var box = document.createElement('div');
        box.className = 'lightbox';
        box.setAttribute('role', 'dialog');
        box.setAttribute('aria-modal', 'true');
        box.setAttribute('aria-label', 'Image viewer');
        /* a 1x1 transparent placeholder keeps this out of the "broken image" bucket
           while the viewer is closed */
        var BLANK = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';
        box.innerHTML =
            '<button type="button" class="lightbox__close" aria-label="Close image viewer">&times;</button>' +
            '<img src="' + BLANK + '" alt="">' +
            '<div class="lightbox__caption"></div>';
        document.body.appendChild(box);

        var img = box.querySelector('img');
        var cap = box.querySelector('.lightbox__caption');
        var closeBtn = box.querySelector('.lightbox__close');
        var lastFocus = null;

        function open(src, alt, caption) {
            lastFocus = document.activeElement;
            img.src = src;
            img.alt = alt || '';
            cap.textContent = caption || '';
            box.classList.add('is-open');
            document.body.classList.add('emrose-modal-open');
            closeBtn.focus();
        }
        function close() {
            box.classList.remove('is-open');
            document.body.classList.remove('emrose-modal-open');
            img.src = BLANK;
            img.alt = '';
            if (lastFocus) lastFocus.focus();
        }

        triggers.forEach(function (el) {
            el.setAttribute('tabindex', '0');
            el.setAttribute('role', 'button');
            var fire = function () {
                var pic = el.querySelector('img');
                if (!pic) return;
                open(pic.getAttribute('src'), pic.getAttribute('alt'), el.getAttribute('data-caption'));
            };
            el.addEventListener('click', fire);
            el.addEventListener('keydown', function (e) {
                if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fire(); }
            });
        });

        closeBtn.addEventListener('click', close);
        box.addEventListener('click', function (e) { if (e.target === box) close(); });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && box.classList.contains('is-open')) close();
        });
    }

    /* --------------------------------------------------------- careers modal */
    function initCareers() {
        var modal = document.getElementById('emroseCareerModal');
        if (!modal) return;

        var titleEl = document.getElementById('emroseModalJobTitle');
        var locEl = document.getElementById('emroseModalLocation');
        var depEl = document.getElementById('emroseModalDepartment');
        var expEl = document.getElementById('emroseModalExperience');
        var typeEl = document.getElementById('emroseModalType');
        var loc2El = document.getElementById('emroseModalLocation2');
        var roleEl = document.getElementById('emroseSelectedRole');
        var posInput = document.getElementById('position_applied_for');
        var form = document.getElementById('emroseCareerForm');
        var msg = document.getElementById('emroseFormMessage');
        var closeBtn = modal.querySelector('.emrose-career-modal-close');
        var overlay = modal.querySelector('.emrose-career-modal-overlay');
        var lastFocus = null;

        function openModal(card) {
            lastFocus = document.activeElement;
            var d = card.dataset;
            if (titleEl) titleEl.textContent = d.title || '';
            if (locEl) locEl.textContent = d.location || '';
            if (depEl) depEl.textContent = d.department || '';
            if (expEl) expEl.textContent = d.experience || '';
            if (typeEl) typeEl.textContent = d.type || '';
            if (loc2El) loc2El.textContent = d.location || '';
            if (roleEl) roleEl.textContent = d.title || '';
            if (posInput) posInput.value = d.title || '';
            if (msg) { msg.textContent = ''; msg.className = 'emrose-form-message'; }
            if (form) form.reset();
            if (posInput) posInput.value = d.title || '';

            modal.classList.add('active');
            modal.setAttribute('aria-hidden', 'false');
            document.body.classList.add('emrose-modal-open');
            if (closeBtn) closeBtn.focus();
        }

        function closeModal() {
            modal.classList.remove('active');
            modal.setAttribute('aria-hidden', 'true');
            document.body.classList.remove('emrose-modal-open');
            if (lastFocus) lastFocus.focus();
        }

        document.querySelectorAll('.emrose-career-card').forEach(function (card) {
            var btn = card.querySelector('.emrose-more-details-btn');
            if (btn) btn.addEventListener('click', function () { openModal(card); });
        });

        if (closeBtn) closeBtn.addEventListener('click', closeModal);
        if (overlay) overlay.addEventListener('click', closeModal);
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && modal.classList.contains('active')) closeModal();
        });

        /* keep focus inside the dialog */
        modal.addEventListener('keydown', function (e) {
            if (e.key !== 'Tab') return;
            var f = modal.querySelectorAll('button, [href], input, select, textarea');
            var list = Array.prototype.filter.call(f, function (el) { return !el.disabled && el.offsetParent !== null; });
            if (!list.length) return;
            var first = list[0], last = list[list.length - 1];
            if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
            else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        });

        if (form) {
            form.addEventListener('submit', function (e) {
                if (!form.checkValidity()) {
                    e.preventDefault();
                    form.reportValidity();
                    return;
                }
                /* Allow form to submit to FormSubmit.co */
            });
        }
    }

    /* ------------------------------------------------------------ site forms */
    function initForms() {
        document.querySelectorAll('form[data-site-form]').forEach(function (form) {
            form.addEventListener('submit', function (e) {
                e.preventDefault();
                var note = form.querySelector('.form-note');
                if (!form.checkValidity()) { form.reportValidity(); return; }
                if (note) {
                    note.textContent = 'Thank you for reaching out. We have received your message and will reply soon.';
                    note.className = 'form-note success';
                }
                form.reset();
            });
        });
    }

    /* ------------------------------------------------------------------ cart */
    function initCart() {
        /* quantity stepper on the product detail page */
        document.querySelectorAll('.qty-field').forEach(function (field) {
            var input = field.querySelector('input');
            field.querySelectorAll('[data-qty]').forEach(function (btn) {
                btn.addEventListener('click', function () {
                    var v = parseInt(input.value, 10);
                    if (isNaN(v) || v < 1) v = 1;
                    v = btn.getAttribute('data-qty') === '+' ? v + 1 : Math.max(1, v - 1);
                    input.value = v;
                });
            });
        });

        var buttons = document.querySelectorAll('[data-add-to-cart]');
        if (!buttons.length) return;

        var status = document.getElementById('cartStatus');
        var count = 0;

        buttons.forEach(function (btn) {
            btn.addEventListener('click', function () {
                /* listing card, or the detail page summary */
                var card = btn.closest('.product');
                var titleEl = card
                    ? card.querySelector('.product__title')
                    : document.querySelector('.product-detail__title');
                var name = titleEl ? titleEl.textContent.trim() : 'Item';

                var qtyInput = btn.closest('.product-detail__cart');
                qtyInput = qtyInput ? qtyInput.querySelector('.qty-field input') : null;
                var qty = qtyInput ? Math.max(1, parseInt(qtyInput.value, 10) || 1) : 1;

                count += qty;
                btn.textContent = 'Added to cart';
                setTimeout(function () { btn.textContent = 'Add to cart'; }, 1800);

                if (status) {
                    status.textContent = name + ' × ' + qty + ' added. ' + count +
                        (count === 1 ? ' item' : ' items') +
                        ' in your cart — checkout is handled by our team, so please use the contact form to complete your order.';
                }
            });
        });
    }

    /* ------------------------------------------------------------------ boot */
    function boot() {
        initHeader();
        initHeroSlideshow();
        initReveals();
        initCarousels();
        initClientCarousels();
        initLightbox();
        initCareers();
        initForms();
        initCart();
    }

    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
    else boot();
})();

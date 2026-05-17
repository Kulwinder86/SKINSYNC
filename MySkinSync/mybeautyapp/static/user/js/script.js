// Mock Product Data


// Recommendations Page Logic
document.addEventListener('DOMContentLoaded', () => {
    const modeSaved = document.getElementById('mode-saved');
    const modeOverride = document.getElementById('mode-override');
    const skinProfileFields = document.getElementById('skin-profile-fields');
    const getRecsBtn = document.getElementById('get-recs-btn');
    const resultsGrid = document.getElementById('results-grid');

    // Dual Range Slider Logic
    const minSlider = document.getElementById('min-price-slider');
    const maxSlider = document.getElementById('max-price-slider');
    const minLabel = document.getElementById('min-price-label');
    const maxLabel = document.getElementById('max-price-label');
    const sliderRange = document.getElementById('slider-range');

    if (minSlider && maxSlider) {
        const priceDisplay = document.getElementById('price-display');
        const updateSlider = () => {
            let minVal = parseInt(minSlider.value);
            let maxVal = parseInt(maxSlider.value);
            const gap = 200;

            if (maxVal - minVal < gap) {
                if (window.event && window.event.target === minSlider) {
                    minSlider.value = maxVal - gap;
                } else {
                    maxSlider.value = minVal + gap;
                }
            }

            minVal = parseInt(minSlider.value);
            maxVal = parseInt(maxSlider.value);

            if (priceDisplay) {
                priceDisplay.innerHTML = `Min: ₹${minVal} &nbsp; Max: ₹${maxVal}`;
            }

            const minRange = parseInt(minSlider.min);
            const maxRange = parseInt(minSlider.max);
            const percentMin = ((minVal - minRange) / (maxRange - minRange)) * 100;
            const percentMax = ((maxVal - minRange) / (maxRange - minRange)) * 100;

            if (sliderRange) {
                sliderRange.style.left = percentMin + "%";
                sliderRange.style.width = (percentMax - percentMin) + "%";
            }
        };

        minSlider.addEventListener('input', updateSlider);
        maxSlider.addEventListener('input', updateSlider);
        updateSlider(); // Init
    }

    // if (modeSaved && modeOverride) {
    //     let currentMode = 'saved';

    //     modeSaved.addEventListener('click', () => {
    //         currentMode = 'saved';
    //         modeSaved.classList.add('active');
    //         modeOverride.classList.remove('active');
    //         if (skinProfileFields) skinProfileFields.style.display = 'none';
    //     });

    //     modeOverride.addEventListener('click', () => {
    //         currentMode = 'override';
    //         modeOverride.classList.add('active');
    //         modeSaved.classList.remove('active');
    //         if (skinProfileFields) skinProfileFields.style.display = 'block';
    //     });

        // getRecsBtn.addEventListener('click', () => {
        //     getRecsBtn.innerHTML = 'Finding Matches... <i class="fas fa-spinner fa-spin" style="margin-left:0.8rem"></i>';
        //     getRecsBtn.disabled = true;

        //     const category = document.getElementById('ov-category') ? document.getElementById('ov-category').value : '';
        //     const minP = minSlider ? minSlider.value : '0';
        //     const maxP = maxSlider ? maxSlider.value : '1000';

        //     setTimeout(() => {
        //         // Construct URL with params
        //         const params = new URLSearchParams({
        //             mode: currentMode,
        //             category: category,
        //             minPrice: minP,
        //             maxPrice: maxP
        //         });

        //         window.location.href = `results.html?${params.toString()}`;
        //     }, 800);
        // });

        // Initial render on recommendations page
    //     renderProducts(mockProducts, resultsGrid);
    // }
        if (modeSaved && modeOverride) {
        modeSaved.addEventListener('click', () => {
            modeSaved.classList.add('active');
            modeOverride.classList.remove('active');
            if (skinProfileFields) skinProfileFields.style.display = 'none';
            
            // Tell the hidden form input we are in SAVED mode
            document.getElementById('search-mode').value = 'saved';
        });

        modeOverride.addEventListener('click', () => {
            modeOverride.classList.add('active');
            modeSaved.classList.remove('active');
            if (skinProfileFields) skinProfileFields.style.display = 'block';
            
            // Tell the hidden form input we are in OVERRIDE mode
            document.getElementById('search-mode').value = 'override';
        });

        // Add a visual spinning icon when they click submit, but let Django redirect!
        if (getRecsBtn) {
            getRecsBtn.addEventListener('click', function() {
                this.innerHTML = 'Finding Matches... <i class="fas fa-spinner fa-spin" style="margin-left:0.8rem"></i>';
                setTimeout(() => { this.disabled = true; }, 50); 
            });
        }
    }
// 🌟 THE FIX for the physical browser "Back" button getting stuck 🌟
    window.addEventListener('pageshow', function(event) {
        // event.persisted checks if the page was loaded from the browser's memory cache (Back button)
        if (event.persisted && getRecsBtn) {
            getRecsBtn.innerHTML = '<i class="fas fa-wand-magic-sparkles" style="margin-right: 0.8rem;"></i> Get Recommendations';
            getRecsBtn.disabled = false;
        }
    });


    // Feedback Page Logic
    const starRating = document.getElementById('star-rating');
    const ratingDesc = document.getElementById('rating-desc');
    const submitFeedbackBtn = document.getElementById('submit-feedback-btn');
    const feedbackForm = document.getElementById('feedback-form');
    const feedbackSuccess = document.getElementById('feedback-success');

    if (starRating) {
        const stars = starRating.querySelectorAll('i');
        const descriptions = {
            1: "1 ⭐ Very Poor",
            2: "2 ⭐ Poor",
            3: "3 ⭐ Average",
            4: "4 ⭐ Good",
            5: "5 ⭐ Excellent"
        };
        let selectedRating = 0;

        stars.forEach(star => {
            star.addEventListener('mouseover', () => {
                const rating = parseInt(star.getAttribute('data-rating'));
                highlightStars(rating, 'hover');
            });

            star.addEventListener('mouseout', () => {
                resetStars();
            });

            star.addEventListener('click', () => {
                selectedRating = parseInt(star.getAttribute('data-rating'));
                highlightStars(selectedRating, 'active');
                if (ratingDesc) ratingDesc.textContent = descriptions[selectedRating];
                const ratingInput = document.getElementById('rating-input');
                if (ratingInput) {
                    ratingInput.value = selectedRating;
                }
            });
        });

        function highlightStars(rating, className) {
            stars.forEach(s => {
                const sRating = parseInt(s.getAttribute('data-rating'));
                if (sRating <= rating) {
                    s.classList.add(className);
                } else {
                    s.classList.remove(className);
                }
            });
        }

        function resetStars() {
            stars.forEach(s => s.classList.remove('hover'));
            if (selectedRating > 0) {
                highlightStars(selectedRating, 'active');
            }
        }
    }

    if (submitFeedbackBtn) {
        submitFeedbackBtn.addEventListener('click', () => {
            if (feedbackForm && feedbackSuccess) {
                feedbackForm.style.display = 'none';
                feedbackSuccess.style.display = 'block';
            }
        });
    }

    // Settings Page Tabs Logic
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    if (tabBtns.length > 0 && tabContents.length > 0) {
        tabBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                // Remove active class from all buttons and hide all contents
                tabBtns.forEach(b => b.classList.remove('active'));
                tabContents.forEach(c => c.style.display = 'none');

                // Add active class to clicked button
                btn.classList.add('active');

                // Show corresponding content
                const tabId = btn.getAttribute('data-tab');
                const targetContent = document.getElementById(tabId);
                if (targetContent) {
                    targetContent.style.display = 'block';
                }
            });
        });
    }
});

function toggleFav(btn) {
    const icon = btn.querySelector('i');
    if (icon.classList.contains('far')) {
        icon.classList.replace('far', 'fas');
        icon.style.color = 'var(--accent-color)';
    } else {
        icon.classList.replace('fas', 'far');
        icon.style.color = 'inherit';
    }
}

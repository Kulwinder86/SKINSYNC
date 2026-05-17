document.addEventListener("DOMContentLoaded", () => {
    // 1. Initialize Tooltips
    const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));

    // 2. Counter Animation for Dashboard Stats
    const counters = document.querySelectorAll('.counter');
    counters.forEach(counter => {
        counter.innerText = '0';
        const updateCounter = () => {
            const target = +counter.getAttribute('data-target');
            const c = +counter.innerText.replace(/,/g, '');
            const increment = target / 50; // adjust speed

            if (c < target) {
                counter.innerText = Math.ceil(c + increment).toLocaleString();
                setTimeout(updateCounter, 20);
            } else {
                counter.innerText = target.toLocaleString();
            }
        };
        updateCounter();
    });

    // 3. Toast Notifications
    const showToast = (message, type = 'success') => {
        let toastContainer = document.querySelector('.toast-container');
        if (!toastContainer) {
            toastContainer = document.createElement('div');
            toastContainer.className = 'toast-container position-fixed bottom-0 end-0 p-3';
            document.body.appendChild(toastContainer);
        }

        const toastEl = document.createElement('div');
        toastEl.className = `toast align-items-center text-white bg-${type} border-0 show`;
        toastEl.setAttribute('role', 'alert');
        toastEl.setAttribute('aria-live', 'assertive');
        toastEl.setAttribute('aria-atomic', 'true');

        toastEl.innerHTML = `
            <div class="d-flex">
                <div class="toast-body fw-medium">
                    <i class="fa-solid fa-circle-check me-2"></i> ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        `;

        toastContainer.appendChild(toastEl);
        
        // Remove after 3 seconds
        setTimeout(() => {
            toastEl.classList.remove('show');
            setTimeout(() => toastEl.remove(), 300);
        }, 3000);
    };

    // Attach Toast to Buttons
    document.querySelectorAll('.action-toast').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const msg = btn.getAttribute('data-toast-msg');
            if (msg) showToast(msg);
        });
    });

    // 4. Delete Confirmations
    document.querySelectorAll('.action-confirm').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const confirmMsg = btn.getAttribute('data-confirm-msg');
            const toastMsg = btn.getAttribute('data-toast-msg');
            if (confirm(confirmMsg || "Are you sure you want to perform this action?")) {
                if (toastMsg) showToast(toastMsg, 'danger');
                // Simulate deleting row
                const row = btn.closest('tr');
                if (row) {
                    row.style.transition = 'opacity 0.3s ease';
                    row.style.opacity = '0';
                    setTimeout(() => row.remove(), 300);
                }
            }
        });
    });

    // 5. Simulate Modal Submit
    document.querySelectorAll('.action-submit-modal').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const modalEl = btn.closest('.modal');
            const msg = btn.getAttribute('data-toast-msg');
            
            // Hide modal
            const modal = bootstrap.Modal.getInstance(modalEl);
            if (modal) modal.hide();
            
            // Show toast
            if (msg) showToast(msg, 'success');
        });
    });

    // 6. Table Searching
    document.querySelectorAll('.table-search').forEach(input => {
        input.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase();
            const tableId = input.getAttribute('data-table');
            const table = document.getElementById(tableId);
            if (!table) return;

            const rows = table.querySelectorAll('tbody tr');
            rows.forEach(row => {
                const text = row.innerText.toLowerCase();
                row.style.display = text.includes(query) ? '' : 'none';
            });
        });
    });

    // 7. Table Filtering (Dropdown)
    document.querySelectorAll('.table-filter').forEach(select => {
        select.addEventListener('change', (e) => {
            const value = e.target.value.toLowerCase();
            const tableId = select.getAttribute('data-table');
            const colIndex = select.getAttribute('data-col'); // specify which column to filter
            const table = document.getElementById(tableId);
            if (!table) return;

            const rows = table.querySelectorAll('tbody tr');
            rows.forEach(row => {
                if (!value) {
                    row.style.display = '';
                    return;
                }
                const cell = row.querySelectorAll('td')[colIndex];
                if (cell) {
                    const cellText = cell.innerText.toLowerCase();
                    row.style.display = cellText.includes(value) ? '' : 'none';
                }
            });
        });
    });

    // 8. Color Picker Sync (For Add Shade / Add Skin Tone Modals)
    const colorPickers = document.querySelectorAll('.color-picker-sync');
    const colorTexts = document.querySelectorAll('.color-text-sync');

    colorPickers.forEach((picker, index) => {
        const textInput = colorTexts[index];
        if (textInput) {
            picker.addEventListener('input', (e) => {
                textInput.value = e.target.value;
            });
            textInput.addEventListener('input', (e) => {
                const val = e.target.value;
                if (/^#[0-9A-F]{6}$/i.test(val)) {
                    picker.value = val;
                }
            });
        }
    });

    // 9. Simple settings form save simulation
    const settingsForm = document.getElementById('settingsForm');
    if (settingsForm) {
        settingsForm.addEventListener('submit', (e) => {
            e.preventDefault();
            showToast('Settings saved successfully!');
        });
    }

    // =========================================
    // Mobile Sidebar Toggle Logic
    // =========================================
    const sidebar = document.getElementById('sidebar');
    const sidebarToggleBtn = document.getElementById('sidebarToggle');
    const sidebarOverlay = document.getElementById('sidebarOverlay');
    const sidebarLinks = document.querySelectorAll('.sidebar-nav-link');

    // Function to open sidebar smoothly
    const openSidebar = () => {
        if (sidebar) sidebar.classList.add('show');
        if (sidebarOverlay) {
            sidebarOverlay.style.display = 'block'; 
            // Small timeout to allow display:block to apply before animating opacity
            setTimeout(() => sidebarOverlay.classList.add('show'), 10);
        }
    };

    // Function to close sidebar smoothly
    const closeSidebar = () => {
        if (sidebar) sidebar.classList.remove('show');
        if (sidebarOverlay) {
            sidebarOverlay.classList.remove('show');
            setTimeout(() => sidebarOverlay.style.display = 'none', 300); // 300ms matches transform transition
        }
    };

    // Toggle sidebar on hamburger button click
    if (sidebarToggleBtn) {
        sidebarToggleBtn.addEventListener('click', () => {
            if (sidebar.classList.contains('show')) {
                closeSidebar();
            } else {
                openSidebar();
            }
        });
    }

    // Close sidebar when clicking the dark overlay outside
    if (sidebarOverlay) {
        sidebarOverlay.addEventListener('click', closeSidebar);
    }

    // Close sidebar when clicking any navigation link (only on mobile)
    sidebarLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (window.innerWidth <= 768) {
                closeSidebar();
            }
        });
    });
});

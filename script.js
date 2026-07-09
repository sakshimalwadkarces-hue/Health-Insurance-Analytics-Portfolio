document.addEventListener("DOMContentLoaded", () => {
    // 1. Initialize Scroll Animations
    AOS.init({ duration: 800, once: true });

    // 2. Dark/Light Mode Toggle Logic
    const themeToggleBtn = document.getElementById('themeToggle');
    const body = document.body;
    
    themeToggleBtn.addEventListener('click', () => {
        body.classList.toggle('dark-mode');
        // Change Icon
        if (body.classList.contains('dark-mode')) {
            themeToggleBtn.innerHTML = '<i class="fa-solid fa-sun"></i>';
        } else {
            themeToggleBtn.innerHTML = '<i class="fa-solid fa-moon"></i>';
        }
    });

    // 3. Floating "Back to Home" Button Logic
    const backToTop = document.getElementById('backToTop');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 400) {
            backToTop.classList.add('visible');
        } else {
            backToTop.classList.remove('visible');
        }
    });

    // 4. Build Interactive Folder Explorer (Using your exact structure!)
    const folderStructure = [
        { name: "Practical_01_Excel_Cleaning", files: ["dataset_raw.csv", "dataset_cleaned.xlsx.csv", "data_dictionary.md", "report_p1.md"] },
        { name: "Practical_02_Statistics_Outliers", files: ["stats_summary.xlsx.csv", "report_p2.md"] },
        { name: "Practical_03_Pivot_Dashboard", files: ["pivot_dashboard.xlsx", "dashboard_preview.png", "report_p3.md"] },
        { name: "Practical_04_PowerQuery_ETL", files: [] },
        { name: "Practical_05_DAX_Modeling", files: ["dax_formulas.txt", "powerbi_model.pbix", "report_p5.md"] },
        { name: "Practical_06_Executive_Dashboard", files: ["Executive_Report.pdf", "Executive_Report.pbix", "report_p6.md"] },
        { name: "Practical_07_Pandas_Inspection", files: ["07_inspection.ipynb", "data_info.txt", "report_p7.md"] },
        { name: "Practical_08_Data_Wrangling", files: ["08_wrangling.ipynb", "clean_dataset.py", "region_sales_aggregated.csv", "report_p8.md"] },
        { name: "Practical_09_Statistical_EDA", files: ["09_statistics.ipynb", "correlation_matrix.csv", "report_p9.md"] },
        { name: "Practical_10_Visualizations", files: ["10_visuals.ipynb"] },
        { name: "Capstone_Auto_EDA_App", files: ["app.py", "README.md", "requirements.md"] }
    ];

    const folderTree = document.getElementById('folder-tree');
    
    folderStructure.forEach(folder => {
        let filesHTML = folder.files.map(file => {
            let path = `../../${folder.name}/${file}`;
            return `<li class="tree-file"><a href="${path}" target="_blank"><i class="fa-solid fa-file-code"></i> ${file}</a></li>`;
        }).join('');
        
        let nodeHTML = `
            <li class="tree-node" onclick="this.classList.toggle('open')">
                <i class="fa-solid fa-folder"></i> ${folder.name}
                <ul class="tree-children">${filesHTML}</ul>
            </li>
        `;
        folderTree.innerHTML += nodeHTML;
    });

    // 5. Interactive Health Analytics Charts (Chart.js)
    Chart.defaults.font.family = "'Poppins', sans-serif";
    Chart.defaults.color = '#718096';
    const commonOptions = { responsive: true, maintainAspectRatio: false };

    // Claims Chart
    new Chart(document.getElementById('claimsChart'), {
        type: 'line',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
            datasets: [{ 
                label: 'Total Claims Approved ($)', 
                data: [12000, 19000, 15000, 22000, 18000, 25000, 29000, 26000], 
                borderColor: '#00B4D8', backgroundColor: 'rgba(0, 180, 216, 0.2)',
                tension: 0.4, fill: true 
            }]
        },
        options: { ...commonOptions, plugins: { title: { display: true, text: 'Monthly Claim Trends' } } }
    });

    // Demographics Chart
    new Chart(document.getElementById('demographicsChart'), {
        type: 'doughnut',
        data: {
            labels: ['Family Plan', 'Senior Plan', 'Individual Plan'],
            datasets: [{ data: [45, 30, 25], backgroundColor: ['#0f4c81', '#00B4D8', '#48CAE4'] }]
        },
        options: { ...commonOptions, plugins: { title: { display: true, text: 'Policy Distribution' } } }
    });

    // Profit Chart
    new Chart(document.getElementById('profitChart'), {
        type: 'bar',
        data: {
            labels: ['Mumbai', 'Delhi', 'Bengaluru', 'Pune'],
            datasets: [{ label: 'Profit Margin (%)', data: [18.5, 12.2, 21.0, 15.4], backgroundColor: '#0f4c81', borderRadius: 6 }]
        },
        options: { ...commonOptions, plugins: { title: { display: true, text: 'Profit by Region' } } }
    });
});
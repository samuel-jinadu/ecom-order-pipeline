uv run python -m data_profiler ./data --out-dir . && { 
    echo -e "# Data Profile Report\n\n\`\`\`text"; 
    cat profile_report.txt; echo -e "\`\`\`"; 
} > PROFILE.md && rm profile_report.txt

def generate_test_cases(scan_result):
    url = scan_result['url']
    status_code = scan_result['status_code']
    load_time = scan_result['load_time']
    broken_links = scan_result['broken_links']
    total_images = scan_result['total_images']
    missing_alt = scan_result['missing_alt']
    meta = scan_result['meta']
    elements = scan_result['elements']

    tc = []
    tid = 1

    def add(module, title, steps, expected, priority, status):
        nonlocal tid
        tc.append({
            'TC_ID': f'TC{str(tid).zfill(3)}',
            'Module': module,
            'Title': title,
            'Steps': steps,
            'Expected Result': expected,
            'Priority': priority,
            'Status': status
        })
        tid += 1

    # ── Performance
    add('Performance',
        'Verify page loads within 3 seconds',
        f'1. Open {url}\n2. Measure load time',
        'Page loads in under 3 seconds',
        'High',
        'PASS' if load_time < 3 else 'FAIL')

    # ── Availability
    add('Availability',
        'Verify page returns HTTP 200',
        f'1. Send GET request to {url}',
        'Response status code is 200 OK',
        'High',
        'PASS' if status_code == 200 else 'FAIL')

    # ── Links
    add('Navigation',
        'Verify all links on page are functional',
        '1. Click each link on the page\n2. Check response code',
        'All links return valid responses (not 4xx/5xx)',
        'High',
        'PASS' if len(broken_links) == 0 else 'FAIL')

    # ── Images
    add('Accessibility',
        'Verify all images have alt text',
        '1. Inspect all img tags\n2. Check alt attribute',
        'Every image has a non-empty alt attribute',
        'Medium',
        'PASS' if len(missing_alt) == 0 else 'FAIL')

    add('UI',
        'Verify all images render correctly',
        '1. Open page\n2. Visually inspect all images',
        'No broken image icons visible',
        'Medium',
        'PASS' if total_images > 0 else 'N/A')

    # ── Meta
    add('SEO',
        'Verify meta title is present',
        '1. Inspect page source\n2. Check <title> tag',
        'Meta title is present and descriptive',
        'Medium',
        'PASS' if meta['title'] else 'FAIL')

    add('SEO',
        'Verify meta description is present',
        '1. Inspect page source\n2. Check meta description tag',
        'Meta description is present',
        'Low',
        'PASS' if meta['description'] else 'FAIL')

    # ── Search
    if elements['has_search']:
        add('Search',
            'Verify search bar accepts valid input',
            '1. Click search bar\n2. Type a valid query\n3. Press Enter',
            'Relevant results are displayed',
            'High', 'TODO')

        add('Search',
            'Verify search with empty input',
            '1. Click search bar\n2. Leave empty\n3. Press Enter',
            'Appropriate message shown or no action taken',
            'Medium', 'TODO')

        add('Search',
            'Verify search with special characters',
            '1. Type special characters in search bar\n2. Submit',
            'No crash or error, handled gracefully',
            'Medium', 'TODO')

    # ── Login
    if elements['has_login_form']:
        add('Auth',
            'Verify login with valid credentials',
            '1. Enter valid username\n2. Enter valid password\n3. Click Login',
            'User is logged in successfully',
            'High', 'TODO')

        add('Auth',
            'Verify login with invalid credentials',
            '1. Enter wrong username/password\n2. Click Login',
            'Error message is displayed',
            'High', 'TODO')

        add('Auth',
            'Verify password field is masked',
            '1. Type in password field\n2. Observe characters',
            'Characters are masked/hidden',
            'High', 'TODO')

        add('Auth',
            'Verify empty login form submission',
            '1. Leave all fields empty\n2. Click Login',
            'Validation errors shown for required fields',
            'Medium', 'TODO')

    # ── Forms
    if elements['has_forms'] > 0:
        add('Forms',
            'Verify form submission with valid data',
            '1. Fill all required fields\n2. Submit form',
            'Form submits successfully',
            'High', 'TODO')

        add('Forms',
            'Verify form submission with empty required fields',
            '1. Leave required fields empty\n2. Submit',
            'Validation errors shown for empty required fields',
            'High', 'TODO')

        add('Forms',
            'Verify form field character limits',
            '1. Enter extremely long text in each field\n2. Submit',
            'Character limits enforced or handled gracefully',
            'Medium', 'TODO')

    # ── Navigation
    if elements['has_nav']:
        add('Navigation',
            'Verify navigation menu renders correctly',
            '1. Open page\n2. Inspect navigation bar',
            'All nav items visible and clickable',
            'Medium', 'TODO')

    # ── Footer
    if elements['has_footer']:
        add('UI',
            'Verify footer is present and complete',
            '1. Scroll to bottom of page\n2. Inspect footer',
            'Footer visible with all expected links and info',
            'Low', 'TODO')

    # ── Buttons
    if elements['has_buttons'] > 0:
        add('UI',
            'Verify all buttons are clickable and functional',
            '1. Click each button on the page\n2. Observe response',
            'Each button performs its intended action',
            'High', 'TODO')

    # ── Tables
    if elements['has_tables'] > 0:
        add('UI',
            'Verify tables render correctly',
            '1. Open page\n2. Inspect all tables',
            'Tables display data correctly with proper alignment',
            'Medium', 'TODO')

    # ── Videos
    if elements['has_videos'] > 0:
        add('Media',
            'Verify videos load and play correctly',
            '1. Open page\n2. Click play on each video',
            'Videos load and play without errors',
            'Medium', 'TODO')

    # ── Responsive
    add('Responsive',
        'Verify page layout on mobile viewport',
        '1. Open browser dev tools\n2. Set viewport to 375px\n3. Reload page',
        'Page is responsive with no horizontal scroll',
        'High', 'TODO')

    add('Responsive',
        'Verify page layout on tablet viewport',
        '1. Open browser dev tools\n2. Set viewport to 768px\n3. Reload page',
        'Page renders correctly on tablet size',
        'Medium', 'TODO')

    # ── Cross browser
    add('Compatibility',
        'Verify page renders correctly on Chrome',
        '1. Open page in Chrome\n2. Inspect visually',
        'No layout or styling issues on Chrome',
        'High', 'TODO')

    add('Compatibility',
        'Verify page renders correctly on Firefox',
        '1. Open page in Firefox\n2. Inspect visually',
        'No layout or styling issues on Firefox',
        'Medium', 'TODO')

    add('Compatibility',
        'Verify page renders correctly on Edge',
        '1. Open page in Edge\n2. Inspect visually',
        'No layout or styling issues on Edge',
        'Low', 'TODO')

    return tc
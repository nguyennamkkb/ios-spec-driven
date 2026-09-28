import SwiftUI

struct NeoShowcase: View {
    @State private var searchText = ""
    @State private var textFieldValue = ""
    @State private var showModal = false
    @State private var textAreaValue = "This is a sample note content with NeoBrutalist styling."
    @State private var segmentSelection = "All"
    @State private var categorySelection = "work"
    @State private var checklistItems = [
        NeoChecklistItem(text: "Buy groceries", isChecked: true),
        NeoChecklistItem(text: "Finish project report"),
        NeoChecklistItem(text: "Call dentist"),
    ]
    @State private var showToast = false
    @State private var bottomTab = "notes"
    @State private var accordionExpanded = true
    @State private var toggleNotifications = true
    @State private var toggleDarkMode = false
    @State private var showAlert = false
    @State private var showMenu = false
    @State private var pickerDate = Date()
    @State private var selectedColor = "default"
    @State private var showActionSheet = false
    @State private var stepperValue = 16
    @State private var imageData: [Data] = []
    @State private var showDrawer = false
    @State private var pickerOpen = false
    @State private var calendarDate = Date()
    @State private var timePickerDate = Date()

    var body: some View {
        scrollContent
            .overlay(NeoModal(isPresented: $showModal) { NeoModalContent() })
            .overlay(alertOverlay)
            .overlay(actionSheetOverlay)
            .overlay(drawerOverlay)
            .neoToast(
                isPresented: $showToast,
                message: "Component created!",
                type: .success
            )
    }

    private var alertOverlay: some View {
        NeoAlert(
            isPresented: $showAlert,
            title: "Delete Note",
            message: "This action cannot be undone.",
            actions: [
                .cancel("Cancel"),
                .confirm("Delete", destructive: true),
            ],
            onAction: { _ in }
        )
    }

    private var actionSheetOverlay: some View {
        NeoActionSheet(
            isPresented: $showActionSheet,
            title: "Note Actions",
            items: [
                NeoActionItem(icon: "pin", title: "Pin"),
                NeoActionItem(icon: "folder", title: "Move"),
                NeoActionItem(icon: "square.and.arrow.up", title: "Share"),
                NeoActionItem(icon: "trash", title: "Delete", destructive: true),
            ],
            onSelect: { _ in }
        )
    }

    private var drawerOverlay: some View {
        NeoDrawer(
            items: [
                NeoDrawerItem(id: "all", icon: "note.text", title: "All Notes", count: 24),
                NeoDrawerItem(id: "work", icon: "briefcase", title: "Work", count: 12),
                NeoDrawerItem(id: "personal", icon: "person", title: "Personal", count: 8),
                NeoDrawerItem(id: "ideas", icon: "lightbulb", title: "Ideas", count: 5),
                NeoDrawerItem(id: "archive", icon: "archivebox", title: "Archive", badge: 3),
                NeoDrawerItem(id: "trash", icon: "trash", title: "Trash"),
            ],
            selection: .constant("all"),
            isOpen: $showDrawer,
            headerTitle: "My Notes",
            headerSubtitle: "6 folders"
        )
    }

    private var scrollContent: some View {
        ScrollView {
            VStack(spacing: NeoTheme.Spacing.xl) {
                sectionGroup1
                sectionGroup2
                sectionGroup3
                sectionGroup4
            }
            .padding(NeoTheme.Spacing.lg)
        }
        .background(NeoTheme.Colors.background)
        .ignoresSafeArea(edges: .bottom)
        .overlay(alignment: .bottomTrailing) {
            if !showModal {
                NeoFAB(icon: "plus") { showModal = true }
                    .padding(.trailing, NeoTheme.Spacing.lg)
                    .padding(.bottom, NeoTheme.Spacing.lg)
            }
        }
    }

    private var sectionGroup1: some View {
        Group {
            headerSection
            buttonsSection
            cardsSection
            noteCardSection
            inputsSection
            checklistSection
            tagsSection
            segmentSection
            bottomBarSection
            toggleSection
        }
    }

    private var sectionGroup2: some View {
        Group {
            accordionSection
            menuSection
            pickerSection
            avatarSection
            colorPickerSection
            datePickerSection
            timePickerSection
            calendarSection
            stepperSection
            imagePickerSection
            imageGridSection
            keyValueSection
        }
    }

    private var sectionGroup3: some View {
        Group {
            progressSection
            barChartSection
            lineChartSection
            pieChartSection
            ringChartSection
            searchBarSection
            swipeSection
            carouselSection
            shimmerSection
        }
    }

    private var sectionGroup4: some View {
        Group {
            listViewSection
            gridViewSection
            archiveSection
            topBarSection
            breadcrumbSection
            pageControlSection
            drawerSection
            alertSection
            actionSheetSection
            toastSection
            emptyStateSection
            fabSection
            modalSection
        }
    }

    private var headerSection: some View {
        VStack(spacing: NeoTheme.Spacing.xs) {
            Text("NeoBrutalism")
                .font(NeoTheme.Typography.title)
                .foregroundColor(NeoTheme.Colors.textPrimary)
                .frame(maxWidth: .infinity, alignment: .leading)

            Text("Design System Preview")
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textSecondary)
                .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private var buttonsSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Buttons")

            NeoButton("Primary Action", icon: "plus") {}
            NeoButton("Secondary Action", variant: .secondary) {}
            NeoButton("Destructive", variant: .primary, icon: "trash") {}
        }
    }

    private var cardsSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Cards")

            NeoCard {
                VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                    Text("Meeting Notes")
                        .font(NeoTheme.Typography.heading)
                        .lineLimit(1)
                    Text("Discuss Q3 roadmap and project timeline with the team.")
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                    HStack {
                        NeoTag("Work", isSelected: true)
                        NeoTag("Urgent")
                        Spacer()
                        Text("TODAY 2:30 PM")
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
            }

            NeoCard {
                HStack(spacing: NeoTheme.Spacing.md) {
                    Image(systemName: "person.circle.fill")
                        .font(.system(size: 40, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.accent)
                    VStack(alignment: .leading, spacing: 4) {
                        Text("John Doe")
                            .font(NeoTheme.Typography.heading)
                        Text("Product Designer")
                            .font(NeoTheme.Typography.body)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                    Spacer()
                }
            }
        }
    }

    private var noteCardSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Note Card")

            NeoNoteCard(
                title: "Meeting Notes",
                content: "Discuss Q3 roadmap and project timeline with the team.",
                date: Date().addingTimeInterval(-3600),
                tags: ["Work", "Urgent"],
                isPinned: true
            )

            NeoNoteCard(
                title: "Shopping List",
                content: "Milk, eggs, bread, butter, coffee beans",
                date: Date().addingTimeInterval(-86400 * 2),
                tags: ["Personal"]
            )
        }
    }

    private var inputsSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Text Fields")

            NeoTextField("Title", text: $textFieldValue, placeholder: "Enter note title")
            NeoTextField("Content", text: $textAreaValue, placeholder: "Start writing...", axis: .vertical)
                .frame(minHeight: 100)
        }
    }

    private var checklistSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Checklist")
            NeoChecklist(items: $checklistItems)
        }
    }

    private var avatarSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Avatar")

            HStack(spacing: NeoTheme.Spacing.lg) {
                NeoAvatar(initials: "JD", size: 48)
                NeoAvatar(initials: "NL", size: 60)
                NeoAvatar(imageName: "person.circle.fill", size: 48)
                Spacer()
            }
        }
    }

    private var tagsSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Tags")

            VStack(spacing: NeoTheme.Spacing.sm) {
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: NeoTheme.Spacing.sm) {
                        NeoTag("Work", isSelected: true)
                        NeoTag("Personal")
                        NeoTag("Ideas")
                        NeoTag("Urgent")
                        NeoTag("Design")
                        NeoTag("Development")
                    }
                    .padding(.horizontal, 1)
                }

                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: NeoTheme.Spacing.sm) {
                        NeoTag("All", isSelected: true)
                        NeoTag("Today")
                        NeoTag("This Week")
                        NeoTag("Archived")
                    }
                    .padding(.horizontal, 1)
                }
            }
        }
    }

    private var segmentSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Segment")
            NeoSegment(options: ["All", "Favorites", "Trash"], selection: $segmentSelection)
            NeoSegment(options: ["Today", "This Week", "Archived"], selection: $segmentSelection)
        }
    }

    private var bottomBarSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Bottom Bar")

            NeoBottomBar(
                items: [
                    NeoBottomBarItem(id: "notes", icon: "note.text", title: "Notes"),
                    NeoBottomBarItem(id: "folders", icon: "folder", title: "Folders"),
                    NeoBottomBarItem(id: "settings", icon: "gearshape", title: "Settings"),
                ],
                selection: $bottomTab
            )
        }
    }

    private var toggleSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Toggle")

            NeoCard {
                VStack(spacing: NeoTheme.Spacing.md) {
                    NeoToggle(isOn: $toggleNotifications, title: "Push Notifications")
                    NeoToggle(isOn: $toggleDarkMode, title: "Dark Mode")
                }
            }
        }
    }

    private var accordionSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Accordion")

            NeoAccordion("Work", count: 5, isExpanded: .constant(true)) {
                VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Meeting Notes") }
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Project Ideas") }
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Action Items") }
                }
                .font(NeoTheme.Typography.body)
                .foregroundColor(NeoTheme.Colors.textPrimary)
            }

            NeoAccordion("Personal", count: 3, isExpanded: $accordionExpanded) {
                VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                    HStack { Image(systemName: "cart").frame(width: 20); Text("Shopping List") }
                    HStack { Image(systemName: "book").frame(width: 20); Text("Journal") }
                }
                .font(NeoTheme.Typography.body)
                .foregroundColor(NeoTheme.Colors.textPrimary)
            }
        }
    }

    private var menuSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Menu")

            NeoMenu(
                title: "More Actions",
                items: [
                    NeoMenuItem(icon: "pin", title: "Pin Note"),
                    NeoMenuItem(icon: "folder", title: "Move to Folder"),
                    NeoMenuItem(icon: "square.and.arrow.up", title: "Share"),
                    NeoMenuItem(icon: "trash", title: "Delete", destructive: true),
                ],
                isOpen: $showMenu,
                onSelect: { _ in }
            )
        }
    }

    private var pickerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Picker")

            NeoPicker(
                "Category",
                selection: $categorySelection,
                options: [
                    ("Work", "work"),
                    ("Personal", "personal"),
                    ("Ideas", "ideas"),
                    ("Archive", "archive"),
                ],
                isOpen: $pickerOpen
            )
        }
    }

    private var progressSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Progress")

            NeoProgress(0.25, showLabel: true)
            NeoProgress(0.65)
            NeoProgressIndeterminate()
        }
    }

    private var colorPickerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Color Picker")

            NeoColorPicker("Folder Color", selectedColor: $selectedColor)
        }
    }

    private var datePickerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Date Picker")

            NeoDatePicker("Date Only", date: $pickerDate, mode: .date)
            NeoDatePicker("Date & Time", date: $pickerDate, mode: .dateTime)
            NeoDatePicker("Time Only", date: $pickerDate, mode: .time)
        }
    }

    private var timePickerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Time Picker")

            NeoTimePicker("Meeting Time", date: $timePickerDate)
            NeoTimePicker(date: $timePickerDate)
        }
    }

    private var calendarSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Calendar")

            NeoCalendar(selectedDate: $calendarDate)
                .padding(NeoTheme.Spacing.sm)
                .background(NeoTheme.Colors.surface)
                .overlay(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
                .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
        }
    }

    private var stepperSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Stepper")

            NeoStepper("Font Size", value: $stepperValue, range: 8...32)
        }
    }

    private var imagePickerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Image Picker")

            NeoImagePicker(selectedData: $imageData)
        }
    }

    private var imageGridSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Image Grid")

            if imageData.isEmpty {
                Text("Add images above to see grid")
                    .font(NeoTheme.Typography.body)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, NeoTheme.Spacing.xl)
                    .background(NeoTheme.Colors.surface)
                    .overlay(
                        RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                            .stroke(NeoTheme.Colors.border.opacity(0.3), lineWidth: NeoTheme.Border.width)
                    )
            } else {
                NeoImageGrid(
                    images: imageData,
                    columns: 3,
                    onDelete: { index in imageData.remove(at: index) }
                )
            }
        }
    }

    private var keyValueSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Key / Value")

            NeoKeyValueList(items: [
                ("Created", "Today at 2:30 PM", nil),
                ("Category", "Work", NeoTheme.Colors.accent),
                ("Tags", "urgent, design", nil),
                ("Size", "2.4 MB", NeoTheme.Colors.textSecondary),
            ])
        }
    }

    private var barChartSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Bar Chart")

            NeoBarChart(
                title: "Notes This Week",
                items: [
                    NeoBarItem(label: "Mon", value: 3, color: NeoTheme.Colors.accent),
                    NeoBarItem(label: "Tue", value: 7, color: NeoTheme.Colors.colorSuccess),
                    NeoBarItem(label: "Wed", value: 5, color: NeoTheme.Colors.accent),
                    NeoBarItem(label: "Thu", value: 9, color: NeoTheme.Colors.colorWarning),
                    NeoBarItem(label: "Fri", value: 4, color: NeoTheme.Colors.destructive),
                    NeoBarItem(label: "Sat", value: 2, color: NeoTheme.Colors.accent),
                    NeoBarItem(label: "Sun", value: 1, color: NeoTheme.Colors.muted),
                ]
            )
        }
    }

    private var lineChartSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Line Chart")

            NeoLineChart(
                title: "Productivity",
                points: [
                    NeoLinePoint(label: "Mon", value: 3),
                    NeoLinePoint(label: "Tue", value: 7),
                    NeoLinePoint(label: "Wed", value: 5),
                    NeoLinePoint(label: "Thu", value: 9),
                    NeoLinePoint(label: "Fri", value: 6),
                    NeoLinePoint(label: "Sat", value: 4),
                    NeoLinePoint(label: "Sun", value: 2),
                ]
            )
        }
    }

    private var pieChartSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Pie Chart")

            NeoPieChart(
                title: "Categories",
                slices: [
                    NeoPieSlice(label: "Work", value: 12, color: NeoTheme.Colors.accent),
                    NeoPieSlice(label: "Personal", value: 8, color: NeoTheme.Colors.colorSuccess),
                    NeoPieSlice(label: "Ideas", value: 5, color: NeoTheme.Colors.colorWarning),
                    NeoPieSlice(label: "Archive", value: 3, color: NeoTheme.Colors.muted),
                ]
            )
        }
    }

    private var ringChartSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Progress Ring")

            NeoProgressRing(title: "Monthly Goal", progress: 0.72)

            NeoProgressRingGroup(
                title: "Categories",
                rings: [
                    ("Work", 0.85, NeoTheme.Colors.accent),
                    ("Personal", 0.45, NeoTheme.Colors.colorSuccess),
                    ("Ideas", 0.3, NeoTheme.Colors.colorWarning),
                ]
            )
        }
    }

    private var searchBarSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Search")

            NeoSearchBar(text: $searchText, placeholder: "Search notes...")
        }
    }

    private var swipeSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Swipe Actions")

            NeoSwipeCard(actions: [
                NeoSwipeAction(icon: "trash", color: NeoTheme.Colors.destructive),
                NeoSwipeAction(icon: "pin", color: NeoTheme.Colors.accent),
            ]) {
                NeoCard {
                    HStack {
                        Text("Swipe left to reveal")
                            .font(NeoTheme.Typography.body)
                        Spacer()
                        Image(systemName: "hand.point.up.left")
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
            }
        }
    }

    private var carouselSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Carousel")

            NeoCarousel(
                pages: [
                    NeoCard { Text("Swipe →").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                    NeoCard { Text("Page 2").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                    NeoCard { Text("Page 3").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                ],
                cardPadding: NeoTheme.Spacing.lg
            )
        }
    }

    private var shimmerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Shimmer / Loading")

            NeoShimmerList(count: 2)
        }
    }

    private var listViewSection: some View {
        let items = ["Meeting Notes", "Shopping List", "Project Ideas", "Journal Entry"]
        return VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "List View")

            NeoListView(items.map(IdentifiableString.init), showsDividers: true) { item in
                HStack {
                    Text(item.value).font(NeoTheme.Typography.body)
                    Spacer()
                    Image(systemName: "chevron.right").font(.caption).foregroundColor(NeoTheme.Colors.muted)
                }
                .padding(.horizontal, NeoTheme.Spacing.md)
                .padding(.vertical, 4)
            }
            .padding(NeoTheme.Spacing.sm)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
        }
    }

    private var gridViewSection: some View {
        let items = [
            (title: "Meeting", sub: "Q3 roadmap"),
            (title: "Shopping", sub: "Groceries"),
            (title: "Ideas", sub: "Brainstorm"),
            (title: "Journal", sub: "Daily"),
            (title: "Tasks", sub: "Todo"),
            (title: "Notes", sub: "Random"),
        ]
        return VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Grid View")

            NeoGridView(items.map { IdentifiableString($0.title) }, columns: 3) { item in
                let safeItem = items.first { $0.title == item.value }
                VStack(spacing: 4) {
                    Text(safeItem?.title ?? "").font(NeoTheme.Typography.caption)
                    Text(safeItem?.sub ?? "").font(.system(size: 9)).foregroundColor(NeoTheme.Colors.textSecondary)
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, NeoTheme.Spacing.md)
                .background(NeoTheme.Colors.surface)
                .overlay(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
            }
        }
    }

    private var archiveSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Archive")

            NeoArchiveList(
                items: [
                    NeoArchiveItem(title: "Old Meeting Notes", subtitle: "Q2 review with the team about roadmap.", folder: "Work", archivedAt: Date().addingTimeInterval(-86400 * 30)),
                    NeoArchiveItem(title: "Shopping List", subtitle: "Weekly groceries.", folder: "Personal", archivedAt: Date().addingTimeInterval(-86400 * 60)),
                    NeoArchiveItem(title: "Project Ideas", subtitle: "Brainstorming for the redesign.", archivedAt: Date().addingTimeInterval(-86400 * 15)),
                ],
                onRestore: { _ in },
                onDelete: { _ in }
            )
        }
    }

    private var topBarSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Top Bar")

            NeoHeader(
                title: "Notes",
                subtitle: "12 notes",
                leading: [NeoHeaderAction(icon: "line.3.horizontal")],
                trailing: [NeoHeaderAction(icon: "magnifyingglass"), NeoHeaderAction(icon: "plus")]
            )
        }
    }

    private var breadcrumbSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Breadcrumb")

            NeoBreadcrumbView(
                items: [
                    NeoBreadcrumbItem(id: "root", title: "My Notes"),
                    NeoBreadcrumbItem(id: "work", title: "Work"),
                    NeoBreadcrumbItem(id: "project", title: "Project X"),
                ],
                currentId: .constant("project"),
                onNavigate: { _ in }
            )
        }
    }

    private var pageControlSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Page Control")
            NeoPageControl(count: 5, currentIndex: .constant(2))
        }
    }

    private var drawerSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Drawer / Side Menu")

            Text("Tap the hamburger button to open the drawer")
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textSecondary)

            NeoButton("Open Drawer", variant: .secondary, icon: "line.3.horizontal") {
                showDrawer = true
            }
        }
    }

    private var alertSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Alert")

            NeoButton("Show Alert", variant: .secondary, icon: "exclamationmark.triangle") {
                showAlert = true
            }
        }
    }

    private var toastSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Toast")

            NeoButton("Show Toast", variant: .secondary) {
                showToast = true
            }
        }
    }

    private var actionSheetSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Action Sheet")

            NeoButton("Show Action Sheet", variant: .secondary) {
                showActionSheet = true
            }
        }
    }

    private var emptyStateSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Empty State")

            NeoEmptyState(
                icon: "note.text",
                title: "No Notes Yet",
                message: "Tap the + button to create your first note.",
                actionTitle: "Create Note",
                action: {}
            )
            .neoCard()
        }
    }

    private var fabSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Floating Action Button")

            HStack(spacing: NeoTheme.Spacing.lg) {
                NeoFAB(icon: "plus") {}
                NeoFAB(icon: "pencil") {}
                NeoFAB(icon: "trash") {}
                Spacer()
            }
        }
    }

    private var modalSection: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            SectionHeader(title: "Modal / Bottom Sheet")

            NeoButton("Open Modal", variant: .secondary, icon: "rectangle.bottomhalf.inset.filled") {
                showModal = true
            }
        }
    }
}

// MARK: - Supporting Views

struct SectionHeader: View {
    let title: String

    var body: some View {
        Text(title.uppercased())
            .font(NeoTheme.Typography.caption)
            .foregroundColor(NeoTheme.Colors.accent)
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.top, NeoTheme.Spacing.sm)
    }
}

struct NeoModalContent: View {
    @State private var titleText = ""

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            Text("New Note")
                .font(NeoTheme.Typography.heading)
                .frame(maxWidth: .infinity, alignment: .leading)

            NeoTextField("Title", text: $titleText, placeholder: "Note title")
            NeoTextField("Content", text: .constant(""), placeholder: "Start writing...", axis: .vertical)
                .frame(minHeight: 100)

            HStack(spacing: NeoTheme.Spacing.sm) {
                NeoTag("Work")
                NeoTag("Personal", isSelected: true)
                Spacer()
            }

            NeoButton("Save", icon: "checkmark") {}
        }
    }
}

#Preview {
    NeoShowcase()
}

struct IdentifiableString: Identifiable {
    let id: String
    let value: String
    init(_ value: String) {
        self.id = value
        self.value = value
    }
}

import SwiftUI

struct BentoShowcase: View {
    @State private var searchText = ""
    @State private var textFieldValue = ""
    @State private var showModal = false
    @State private var textAreaValue = "This is a sample note content with BentoBrutalist styling."
    @State private var segmentSelection = "All"
    @State private var categorySelection = "work"
    @State private var checklistItems = [
        BentoChecklistItem(text: "Buy groceries", isChecked: true),
        BentoChecklistItem(text: "Finish project report"),
        BentoChecklistItem(text: "Call dentist"),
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
            .overlay(BentoModal(isPresented: $showModal) { BentoModalContent() })
            .overlay(alertOverlay)
            .overlay(actionSheetOverlay)
            .overlay(drawerOverlay)
            .bentoToast(
                isPresented: $showToast,
                message: "Component created!",
                type: BentoToastType.success
            )
    }

    private var alertOverlay: some View {
        BentoAlert(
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
        BentoActionSheet(
            isPresented: $showActionSheet,
            title: "Note Actions",
            items: [
                BentoActionItem(icon: "pin", title: "Pin"),
                BentoActionItem(icon: "folder", title: "Move"),
                BentoActionItem(icon: "square.and.arrow.up", title: "Share"),
                BentoActionItem(icon: "trash", title: "Delete", destructive: true),
            ],
            onSelect: { _ in }
        )
    }

    private var drawerOverlay: some View {
        BentoDrawer(
            items: [
                BentoDrawerItem(id: "all", icon: "note.text", title: "All Notes", count: 24),
                BentoDrawerItem(id: "work", icon: "briefcase", title: "Work", count: 12),
                BentoDrawerItem(id: "personal", icon: "person", title: "Personal", count: 8),
                BentoDrawerItem(id: "ideas", icon: "lightbulb", title: "Ideas", count: 5),
                BentoDrawerItem(id: "archive", icon: "archivebox", title: "Archive", badge: 3),
                BentoDrawerItem(id: "trash", icon: "trash", title: "Trash"),
            ],
            selection: .constant("all"),
            isOpen: $showDrawer,
            headerTitle: "My Notes",
            headerSubtitle: "6 folders"
        )
    }

    private var scrollContent: some View {
        ScrollView {
            VStack(spacing: BentoTheme.Spacing.xl) {
                sectionGroup1
                sectionGroup2
                sectionGroup3
                sectionGroup4
            }
            .padding(BentoTheme.Spacing.lg)
        }
        .background(BentoTheme.Colors.background)
        .ignoresSafeArea(edges: .bottom)
        .overlay(alignment: .bottomTrailing) {
            if !showModal {
                BentoFAB(icon: "plus") { showModal = true }
                    .padding(.trailing, BentoTheme.Spacing.lg)
                    .padding(.bottom, BentoTheme.Spacing.lg)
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
        VStack(spacing: BentoTheme.Spacing.xs) {
            Text("BentoBrutalism")
                .font(BentoTheme.Typography.title)
                .foregroundColor(BentoTheme.Colors.textPrimary)
                .frame(maxWidth: .infinity, alignment: .leading)

            Text("Design System Preview")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textSecondary)
                .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private var buttonsSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Buttons")

            BentoButton("Primary Action", icon: "plus") {}
            BentoButton("Secondary Action", variant: .secondary) {}
            BentoButton("Destructive", variant: .primary, icon: "trash") {}
        }
    }

    private var cardsSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Cards")

            BentoCard {
                VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                    Text("Meeting Notes")
                        .font(BentoTheme.Typography.heading)
                        .lineLimit(1)
                    Text("Discuss Q3 roadmap and project timeline with the team.")
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                    HStack {
                        BentoTag("Work", isSelected: true)
                        BentoTag("Urgent")
                        Spacer()
                        Text("TODAY 2:30 PM")
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
            }

            BentoCard {
                HStack(spacing: BentoTheme.Spacing.md) {
                    Image(systemName: "person.circle.fill")
                        .font(.system(size: 40, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.accent)
                    VStack(alignment: .leading, spacing: 4) {
                        Text("John Doe")
                            .font(BentoTheme.Typography.heading)
                        Text("Product Designer")
                            .font(BentoTheme.Typography.body)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                    Spacer()
                }
            }
        }
    }

    private var noteCardSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Note Card")

            BentoNoteCard(
                title: "Meeting Notes",
                content: "Discuss Q3 roadmap and project timeline with the team.",
                date: Date().addingTimeInterval(-3600),
                tags: ["Work", "Urgent"],
                isPinned: true
            )

            BentoNoteCard(
                title: "Shopping List",
                content: "Milk, eggs, bread, butter, coffee beans",
                date: Date().addingTimeInterval(-86400 * 2),
                tags: ["Personal"]
            )
        }
    }

    private var inputsSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Text Fields")

            BentoTextField("Title", text: $textFieldValue, placeholder: "Enter note title")
            BentoTextField("Content", text: $textAreaValue, placeholder: "Start writing...", axis: .vertical)
                .frame(minHeight: 100)
        }
    }

    private var checklistSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Checklist")
            BentoChecklist(items: $checklistItems)
        }
    }

    private var avatarSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Avatar")

            HStack(spacing: BentoTheme.Spacing.lg) {
                BentoAvatar(initials: "JD", size: 48)
                BentoAvatar(initials: "NL", size: 60)
                BentoAvatar(imageName: "person.circle.fill", size: 48)
                Spacer()
            }
        }
    }

    private var tagsSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Tags")

            VStack(spacing: BentoTheme.Spacing.sm) {
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: BentoTheme.Spacing.sm) {
                        BentoTag("Work", isSelected: true)
                        BentoTag("Personal")
                        BentoTag("Ideas")
                        BentoTag("Urgent")
                        BentoTag("Design")
                        BentoTag("Development")
                    }
                    .padding(.horizontal, 1)
                }

                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: BentoTheme.Spacing.sm) {
                        BentoTag("All", isSelected: true)
                        BentoTag("Today")
                        BentoTag("This Week")
                        BentoTag("Archived")
                    }
                    .padding(.horizontal, 1)
                }
            }
        }
    }

    private var segmentSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Segment")
            BentoSegment(options: ["All", "Favorites", "Trash"], selection: $segmentSelection)
            BentoSegment(options: ["Today", "This Week", "Archived"], selection: $segmentSelection)
        }
    }

    private var bottomBarSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Bottom Bar")

            BentoBottomBar(
                items: [
                    BentoBottomBarItem(id: "notes", icon: "note.text", title: "Notes"),
                    BentoBottomBarItem(id: "folders", icon: "folder", title: "Folders"),
                    BentoBottomBarItem(id: "settings", icon: "gearshape", title: "Settings"),
                ],
                selection: $bottomTab
            )
        }
    }

    private var toggleSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Toggle")

            BentoCard {
                VStack(spacing: BentoTheme.Spacing.md) {
                    BentoToggle(isOn: $toggleNotifications, title: "Push Notifications")
                    BentoToggle(isOn: $toggleDarkMode, title: "Dark Mode")
                }
            }
        }
    }

    private var accordionSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Accordion")

            BentoAccordion("Work", count: 5, isExpanded: .constant(true)) {
                VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Meeting Notes") }
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Project Ideas") }
                    HStack { Image(systemName: "doc.text").frame(width: 20); Text("Action Items") }
                }
                .font(BentoTheme.Typography.body)
                .foregroundColor(BentoTheme.Colors.textPrimary)
            }

            BentoAccordion("Personal", count: 3, isExpanded: $accordionExpanded) {
                VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                    HStack { Image(systemName: "cart").frame(width: 20); Text("Shopping List") }
                    HStack { Image(systemName: "book").frame(width: 20); Text("Journal") }
                }
                .font(BentoTheme.Typography.body)
                .foregroundColor(BentoTheme.Colors.textPrimary)
            }
        }
    }

    private var menuSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Menu")

            BentoMenu(
                title: "More Actions",
                items: [
                    BentoMenuItem(icon: "pin", title: "Pin Note"),
                    BentoMenuItem(icon: "folder", title: "Move to Folder"),
                    BentoMenuItem(icon: "square.and.arrow.up", title: "Share"),
                    BentoMenuItem(icon: "trash", title: "Delete", destructive: true),
                ],
                isOpen: $showMenu,
                onSelect: { _ in }
            )
        }
    }

    private var pickerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Picker")

            BentoPicker(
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
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Progress")

            BentoProgress(0.25, showLabel: true)
            BentoProgress(0.65)
            BentoProgressIndeterminate()
        }
    }

    private var colorPickerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Color Picker")

            BentoColorPicker("Folder Color", selectedColor: $selectedColor)
        }
    }

    private var datePickerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Date Picker")

            BentoDatePicker("Date Only", date: $pickerDate, mode: .date)
            BentoDatePicker("Date & Time", date: $pickerDate, mode: .dateTime)
            BentoDatePicker("Time Only", date: $pickerDate, mode: .time)
        }
    }

    private var timePickerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Time Picker")

            BentoTimePicker("Meeting Time", date: $timePickerDate)
            BentoTimePicker(date: $timePickerDate)
        }
    }

    private var calendarSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Calendar")

            BentoCalendar(selectedDate: $calendarDate)
                .padding(BentoTheme.Spacing.sm)
                .background(BentoTheme.Colors.surface)
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
                .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        }
    }

    private var stepperSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Stepper")

            BentoStepper("Font Size", value: $stepperValue, range: 8...32)
        }
    }

    private var imagePickerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Image Picker")

            BentoImagePicker(selectedData: $imageData)
        }
    }

    private var imageGridSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Image Grid")

            if imageData.isEmpty {
                Text("Add images above to see grid")
                    .font(BentoTheme.Typography.body)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, BentoTheme.Spacing.xl)
                    .background(BentoTheme.Colors.surface)
                    .overlay(
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                            .stroke(BentoTheme.Colors.border.opacity(0.3), lineWidth: BentoTheme.Border.width)
                    )
            } else {
                BentoImageGrid(
                    images: imageData,
                    columns: 3,
                    onDelete: { index in imageData.remove(at: index) }
                )
            }
        }
    }

    private var keyValueSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Key / Value")

            BentoKeyValueList(items: [
                ("Created", "Today at 2:30 PM", nil),
                ("Category", "Work", BentoTheme.Colors.accent),
                ("Tags", "urgent, design", nil),
                ("Size", "2.4 MB", BentoTheme.Colors.textSecondary),
            ])
        }
    }

    private var barChartSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Bar Chart")

            BentoBarChart(
                title: "Notes This Week",
                items: [
                    BentoBarItem(label: "Mon", value: 3, color: BentoTheme.Colors.accent),
                    BentoBarItem(label: "Tue", value: 7, color: BentoTheme.Colors.colorSuccess),
                    BentoBarItem(label: "Wed", value: 5, color: BentoTheme.Colors.accent),
                    BentoBarItem(label: "Thu", value: 9, color: BentoTheme.Colors.colorWarning),
                    BentoBarItem(label: "Fri", value: 4, color: BentoTheme.Colors.destructive),
                    BentoBarItem(label: "Sat", value: 2, color: BentoTheme.Colors.accent),
                    BentoBarItem(label: "Sun", value: 1, color: BentoTheme.Colors.muted),
                ]
            )
        }
    }

    private var lineChartSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Line Chart")

            BentoLineChart(
                title: "Productivity",
                points: [
                    BentoLinePoint(label: "Mon", value: 3),
                    BentoLinePoint(label: "Tue", value: 7),
                    BentoLinePoint(label: "Wed", value: 5),
                    BentoLinePoint(label: "Thu", value: 9),
                    BentoLinePoint(label: "Fri", value: 6),
                    BentoLinePoint(label: "Sat", value: 4),
                    BentoLinePoint(label: "Sun", value: 2),
                ]
            )
        }
    }

    private var pieChartSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Pie Chart")

            BentoPieChart(
                title: "Categories",
                slices: [
                    BentoPieSlice(label: "Work", value: 12, color: BentoTheme.Colors.accent),
                    BentoPieSlice(label: "Personal", value: 8, color: BentoTheme.Colors.colorSuccess),
                    BentoPieSlice(label: "Ideas", value: 5, color: BentoTheme.Colors.colorWarning),
                    BentoPieSlice(label: "Archive", value: 3, color: BentoTheme.Colors.muted),
                ]
            )
        }
    }

    private var ringChartSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Progress Ring")

            BentoProgressRing(title: "Monthly Goal", progress: 0.72)

            BentoProgressRingGroup(
                title: "Categories",
                rings: [
                    ("Work", 0.85, BentoTheme.Colors.accent),
                    ("Personal", 0.45, BentoTheme.Colors.colorSuccess),
                    ("Ideas", 0.3, BentoTheme.Colors.colorWarning),
                ]
            )
        }
    }

    private var searchBarSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Search")

            BentoSearchBar(text: $searchText, placeholder: "Search notes...")
        }
    }

    private var swipeSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Swipe Actions")

            BentoSwipeCard(actions: [
                BentoSwipeAction(icon: "trash", color: BentoTheme.Colors.destructive),
                BentoSwipeAction(icon: "pin", color: BentoTheme.Colors.accent),
            ]) {
                BentoCard {
                    HStack {
                        Text("Swipe left to reveal")
                            .font(BentoTheme.Typography.body)
                        Spacer()
                        Image(systemName: "hand.point.up.left")
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
            }
        }
    }

    private var carouselSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Carousel")

            BentoCarousel(
                pages: [
                    BentoCard { Text("Swipe →").font(BentoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                    BentoCard { Text("Page 2").font(BentoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                    BentoCard { Text("Page 3").font(BentoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 60) },
                ],
                cardPadding: BentoTheme.Spacing.lg
            )
        }
    }

    private var shimmerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Shimmer / Loading")

            BentoShimmerList(count: 2)
        }
    }

    private var listViewSection: some View {
        let items = ["Meeting Notes", "Shopping List", "Project Ideas", "Journal Entry"]
        return VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "List View")

            BentoListView(items.map(IdentifiableString.init), showsDividers: true) { item in
                HStack {
                    Text(item.value).font(BentoTheme.Typography.body)
                    Spacer()
                    Image(systemName: "chevron.right").font(.caption).foregroundColor(BentoTheme.Colors.muted)
                }
                .padding(.horizontal, BentoTheme.Spacing.md)
                .padding(.vertical, 4)
            }
            .padding(BentoTheme.Spacing.sm)
            .background(BentoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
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
        return VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Grid View")

            BentoGridView(items.map { BentoIdentifiableString($0.title) }, columns: 3) { item in
                let safeItem = items.first { $0.title == item.value }
                VStack(spacing: 4) {
                    Text(safeItem?.title ?? "").font(BentoTheme.Typography.caption)
                    Text(safeItem?.sub ?? "").font(.system(size: 9)).foregroundColor(BentoTheme.Colors.textSecondary)
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, BentoTheme.Spacing.md)
                .background(BentoTheme.Colors.surface)
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
            }
        }
    }

    private var archiveSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Archive")

            BentoArchiveList(
                items: [
                    BentoArchiveItem(title: "Old Meeting Notes", subtitle: "Q2 review with the team about roadmap.", folder: "Work", archivedAt: Date().addingTimeInterval(-86400 * 30)),
                    BentoArchiveItem(title: "Shopping List", subtitle: "Weekly groceries.", folder: "Personal", archivedAt: Date().addingTimeInterval(-86400 * 60)),
                    BentoArchiveItem(title: "Project Ideas", subtitle: "Brainstorming for the redesign.", archivedAt: Date().addingTimeInterval(-86400 * 15)),
                ],
                onRestore: { _ in },
                onDelete: { _ in }
            )
        }
    }

    private var topBarSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Top Bar")

            BentoHeader(
                title: "Notes",
                subtitle: "12 notes",
                leading: [BentoHeaderAction(icon: "line.3.horizontal")],
                trailing: [BentoHeaderAction(icon: "magnifyingglass"), BentoHeaderAction(icon: "plus")]
            )
        }
    }

    private var breadcrumbSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Breadcrumb")

            BentoBreadcrumbView(
                items: [
                    BentoBreadcrumbItem(id: "root", title: "My Notes"),
                    BentoBreadcrumbItem(id: "work", title: "Work"),
                    BentoBreadcrumbItem(id: "project", title: "Project X"),
                ],
                currentId: .constant("project"),
                onNavigate: { _ in }
            )
        }
    }

    private var pageControlSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Page Control")
            BentoPageControl(count: 5, currentIndex: .constant(2))
        }
    }

    private var drawerSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Drawer / Side Menu")

            Text("Tap the hamburger button to open the drawer")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textSecondary)

            BentoButton("Open Drawer", variant: .secondary, icon: "line.3.horizontal") {
                showDrawer = true
            }
        }
    }

    private var alertSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Alert")

            BentoButton("Show Alert", variant: .secondary, icon: "exclamationmark.triangle") {
                showAlert = true
            }
        }
    }

    private var toastSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Toast")

            BentoButton("Show Toast", variant: .secondary) {
                showToast = true
            }
        }
    }

    private var actionSheetSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Action Sheet")

            BentoButton("Show Action Sheet", variant: .secondary) {
                showActionSheet = true
            }
        }
    }

    private var emptyStateSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Empty State")

            BentoEmptyState(
                icon: "note.text",
                title: "No Notes Yet",
                message: "Tap the + button to create your first note.",
                actionTitle: "Create Note",
                action: {}
            )
            .bentoCard()
        }
    }

    private var fabSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Floating Action Button")

            HStack(spacing: BentoTheme.Spacing.lg) {
                BentoFAB(icon: "plus") {}
                BentoFAB(icon: "pencil") {}
                BentoFAB(icon: "trash") {}
                Spacer()
            }
        }
    }

    private var modalSection: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            BentoSectionHeader(title: "Modal / Bottom Sheet")

            BentoButton("Open Modal", variant: .secondary, icon: "rectangle.bottomhalf.inset.filled") {
                showModal = true
            }
        }
    }
}

// MARK: - Supporting Views

fileprivate struct BentoSectionHeader: View {
    let title: String

    var body: some View {
        Text(title.uppercased())
            .font(BentoTheme.Typography.caption)
            .foregroundColor(BentoTheme.Colors.accent)
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.top, BentoTheme.Spacing.sm)
    }
}

struct BentoModalContent: View {
    @State private var titleText = ""

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            Text("New Note")
                .font(BentoTheme.Typography.heading)
                .frame(maxWidth: .infinity, alignment: .leading)

            BentoTextField("Title", text: $titleText, placeholder: "Note title")
            BentoTextField("Content", text: .constant(""), placeholder: "Start writing...", axis: .vertical)
                .frame(minHeight: 100)

            HStack(spacing: BentoTheme.Spacing.sm) {
                BentoTag("Work")
                BentoTag("Personal", isSelected: true)
                Spacer()
            }

            BentoButton("Save", icon: "checkmark") {}
        }
    }
}

#Preview {
    BentoShowcase()
}

fileprivate struct BentoIdentifiableString: Identifiable {
    let id: String
    let value: String
    init(_ value: String) {
        self.id = value
        self.value = value
    }
}

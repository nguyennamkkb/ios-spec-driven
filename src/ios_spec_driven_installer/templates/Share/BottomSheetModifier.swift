//
//  BottomSheetModifier.swift
//  home-ai-namnl
//
//  Created by Nguyen Luong Nam on 10/4/26.
//
import SwiftUI

private struct BottomSheetHeightPreferenceKey: PreferenceKey {
    static var defaultValue: CGFloat = 0

    static func reduce(value: inout CGFloat, nextValue: () -> CGFloat) {
        value = max(value, nextValue())
    }
}

private extension View {
    func measureHeight(_ onChange: @escaping (CGFloat) -> Void) -> some View {
        background(
            GeometryReader { proxy in
                Color.clear
                    .preference(
                        key: BottomSheetHeightPreferenceKey.self,
                        value: proxy.size.height
                    )
            }
        )
        .onPreferenceChange(BottomSheetHeightPreferenceKey.self, perform: onChange)
    }
}

struct AutoSizingBottomSheet<SheetContent: View>: View {
    @Binding var isPresented: Bool

    let maxHeightRatio: CGFloat
    let showsDragIndicator: Bool
    let tapOutsideToDismiss: Bool
    let backgroundColor: String
    let showDimBackground: Bool
    let onDismiss: (() -> Void)?
    let sheetContent: () -> SheetContent

    @State private var measuredContentHeight: CGFloat = 0
    @GestureState private var dragTranslation: CGFloat = 0
    @State private var sheetOffset: CGFloat = 0
    @State private var isVisible: Bool = false

    init(
        isPresented: Binding<Bool>,
        maxHeightRatio: CGFloat = 0.85,
        showsDragIndicator: Bool = true,
        tapOutsideToDismiss: Bool = true,
        backgroundColor: String = "#212121",
        showDimBackground: Bool = true,
        onDismiss: (() -> Void)? = nil,
        @ViewBuilder content: @escaping () -> SheetContent
    ) {
        _isPresented = isPresented
        self.maxHeightRatio = maxHeightRatio
        self.showsDragIndicator = showsDragIndicator
        self.tapOutsideToDismiss = tapOutsideToDismiss
        sheetContent = content
        self.backgroundColor = backgroundColor
        self.showDimBackground = showDimBackground
        self.onDismiss = onDismiss
    }

    var body: some View {
        GeometryReader { proxy in
            let maxSheetHeight = proxy.size.height * maxHeightRatio
            let totalMeasuredHeight = measuredContentHeight + topAccessoryHeight + bottomPadding
            let finalSheetHeight = min(max(totalMeasuredHeight, minimumHeight), maxSheetHeight)
            let needsScroll = totalMeasuredHeight > maxSheetHeight
            let currentOffset = max(sheetOffset + dragTranslation, 0)

            ZStack(alignment: .bottom) {
                if isVisible {
                    sheetContainer(
                        finalSheetHeight: finalSheetHeight,
                        needsScroll: needsScroll,
                        backgroundColor: backgroundColor
                    )
                    .offset(y: currentOffset)
                    .gesture(tapOutsideToDismiss ? dragGesture(screenHeight: proxy.size.height) : nil)
                    .ignoresSafeArea(edges: .bottom)
                }
            }
            .frame(width: proxy.size.width, height: proxy.size.height, alignment: .bottom)
            .background {
                if isVisible && showDimBackground {
                    Color.black
                        .opacity(backgroundOpacity(for: currentOffset))
                        .ignoresSafeArea()
                }
            }
            .overlay(alignment: .top) {
                if isVisible && tapOutsideToDismiss {
                    Color.clear
                        .contentShape(Rectangle())
                        .frame(maxWidth: .infinity)
                        .frame(height: max(proxy.size.height - finalSheetHeight + currentOffset, 0))
                        .ignoresSafeArea(edges: .top)
                        .onTapGesture {
                            dismiss(from: proxy.size.height)
                        }
                }
            }
            .onAppear {
                if isPresented {
                    isVisible = true
                    sheetOffset = proxy.size.height

                    DispatchQueue.main.async {
                        withAnimation(.spring(response: 0.38, dampingFraction: 0.82)) {
                            sheetOffset = 0
                        }
                    }
                }
            }
            .onChange(of: isPresented) { presented in
                if presented {
                    isVisible = true
                    sheetOffset = proxy.size.height

                    DispatchQueue.main.async {
                        withAnimation(.spring(response: 0.38, dampingFraction: 0.82)) {
                            sheetOffset = 0
                        }
                    }
                } else if isVisible {
                    dismiss(from: proxy.size.height)
                }
            }
        }
    }

    @ViewBuilder
    private func sheetContainer(
        finalSheetHeight: CGFloat,
        needsScroll: Bool,
        backgroundColor: String = "#212121"
    ) -> some View {
        VStack(spacing: 0) {
//            if showsDragIndicator {
//                Capsule()
//                    .fill(Color.secondary.opacity(0.35))
//                    .frame(width: 42, height: 5)
//                    .padding(.top, 10)
//                    .padding(.bottom, 12)
//            }
            Color.clear.frame(height: 10)

            Group {
                if needsScroll {
                    ScrollView(.vertical, showsIndicators: true) {
                        contentBody
                    }
                } else {
                    contentBody
                }
            }
        }
        .frame(maxWidth: .infinity)
        .frame(height: finalSheetHeight, alignment: .top)
        .background(
            RoundedRectangle(cornerRadius: 24, style: .continuous)
                .fill(Color(hex: backgroundColor))
        )
    }

    private var contentBody: some View {
        sheetContent()
            .padding(.horizontal, 16)
            .padding(.bottom, bottomPadding)
            .measureHeight { height in
                if abs(measuredContentHeight - height) > 1 {
                    measuredContentHeight = height
                }
            }
    }

    private func dragGesture(screenHeight: CGFloat) -> some Gesture {
        DragGesture()
            .updating($dragTranslation) { value, state, _ in
                if value.translation.height > 0 {
                    state = value.translation.height
                }
            }
            .onEnded { value in
                let translation = max(value.translation.height, 0)

                if translation > 120 {
                    sheetOffset = translation
                    dismiss(from: screenHeight)
                } else {
                    withAnimation(.spring(response: 0.32, dampingFraction: 0.86)) {
                        sheetOffset = 0
                    }
                }
            }
    }

    private func dismiss(from screenHeight: CGFloat) {
        withAnimation(.easeOut(duration: 0.22)) {
            sheetOffset = screenHeight
        }

        DispatchQueue.main.asyncAfter(deadline: .now() + 0.22) {
            isVisible = false
            isPresented = false
            sheetOffset = 0
            onDismiss?()
        }
    }

    private func backgroundOpacity(for offset: CGFloat) -> Double {
        let baseOpacity = 0.35
        let progress = min(max(offset / 300, 0), 1)
        return baseOpacity * (1 - progress)
    }

    private var topAccessoryHeight: CGFloat {
        showsDragIndicator ? 27 : 0
    }

    private var bottomPadding: CGFloat {
        20
    }

    private var minimumHeight: CGFloat {
        showsDragIndicator ? 60 : 40
    }
}

struct BottomSheetModifier<SheetContent: View>: ViewModifier {
    @Binding var isPresented: Bool
    let maxHeightRatio: CGFloat
    let tapOutsideToDismiss: Bool
    let showsDragIndicator: Bool
    var backgroundColor: String = "#212121"
    var showDimBackground: Bool = true
    var onDismiss: (() -> Void)?
    let sheetContent: () -> SheetContent

    func body(content: Content) -> some View {
        ZStack {
            content

            AutoSizingBottomSheet(
                isPresented: $isPresented,
                maxHeightRatio: maxHeightRatio,
                showsDragIndicator: showsDragIndicator,
                tapOutsideToDismiss: tapOutsideToDismiss,
                backgroundColor: backgroundColor,
                showDimBackground: showDimBackground,
                onDismiss: onDismiss,
                content: sheetContent
            )
            .ignoresSafeArea()
        }
    }
}

extension View {
    func autoSizingBottomSheet<SheetContent: View>(
        isPresented: Binding<Bool>,
        maxHeightRatio: CGFloat = 0.85,
        showsDragIndicator: Bool = true,
        tapOutsideToDismiss: Bool = true,
        backgroundColor: String = "#212121",
        showDimBackground: Bool = true,
        onDismiss: (() -> Void)? = nil,
        @ViewBuilder content: @escaping () -> SheetContent
    ) -> some View {
        modifier(
            BottomSheetModifier(
                isPresented: isPresented,
                maxHeightRatio: maxHeightRatio,
                tapOutsideToDismiss: tapOutsideToDismiss,
                showsDragIndicator: showsDragIndicator,
                backgroundColor: backgroundColor,
                showDimBackground: showDimBackground,
                onDismiss: onDismiss,
                sheetContent: content
            )
        )
    }

    func autoSizingBottomSheet<Item: Identifiable, SheetContent: View>(
        item: Binding<Item?>,
        maxHeightRatio: CGFloat = 0.85,
        showsDragIndicator: Bool = true,
        tapOutsideToDismiss: Bool = true,
        backgroundColor: String = "#212121",
        showDimBackground: Bool = true,
        onDismiss: (() -> Void)? = nil,
        @ViewBuilder content: @escaping (Item) -> SheetContent
    ) -> some View {
        let isPresented = Binding<Bool>(
            get: { item.wrappedValue != nil },
            set: { if !$0 { item.wrappedValue = nil } }
        )
        return autoSizingBottomSheet(
            isPresented: isPresented,
            maxHeightRatio: maxHeightRatio,
            showsDragIndicator: showsDragIndicator,
            tapOutsideToDismiss: tapOutsideToDismiss,
            backgroundColor: backgroundColor,
            showDimBackground: showDimBackground,
            onDismiss: {
                item.wrappedValue = nil
                onDismiss?()
            }
        ) {
            if let unwrappedItem = item.wrappedValue {
                content(unwrappedItem)
            }
        }
    }
}

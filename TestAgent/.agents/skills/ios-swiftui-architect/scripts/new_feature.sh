#!/usr/bin/env bash
# Scaffold a new MVVM feature (View + ViewModel + Components/).
#
# Usage: ./new_feature.sh <FeatureName> [SourceRoot] [--analytics]
#   FeatureName  PascalCase, without a "View"/"ViewModel" suffix (e.g. ProductDetail, OTPVerify)
#   SourceRoot   folder containing Features/ (default: current directory)
#   --analytics  add .trackScreen(...) and register the case in AnalyticsScreen.swift
#
# Compatible with macOS default bash 3.2 and BSD sed.
set -euo pipefail

die() { echo "error: $*" >&2; exit 1; }

NAME=""; ROOT="."; ANALYTICS=false
for arg in "$@"; do
  case "$arg" in
    --analytics) ANALYTICS=true ;;
    -*) die "unknown option $arg" ;;
    *) if [[ -z "$NAME" ]]; then NAME="$arg"; else ROOT="$arg"; fi ;;
  esac
done

[[ -n "$NAME" ]] || die "missing feature name, e.g. ProductDetail"
[[ "$NAME" =~ ^[A-Z][A-Za-z0-9]*$ ]] || die "'$NAME' must be PascalCase letters/digits (e.g. ProductDetail)"
case "$NAME" in
  *ViewModel|*View) die "drop the suffix: use '${NAME%View*}' — the script adds View/ViewModel itself" ;;
esac
[[ -d "$ROOT" ]] || die "source root '$ROOT' does not exist"

DIR="$ROOT/Features/$NAME"
[[ ! -e "$DIR" ]] || die "already exists: $DIR"

# Acronym-aware naming: OTPVerify -> otp_verify -> otpVerify ; URLPreview -> url_preview -> urlPreview
SNAKE=$(echo "$NAME" | sed -E 's/([A-Z]+)([A-Z][a-z])/\1_\2/g; s/([a-z0-9])([A-Z])/\1_\2/g' | tr '[:upper:]' '[:lower:]')
CAMEL=$(echo "$SNAKE" | awk -F_ '{ printf "%s", $1; for (i = 2; i <= NF; i++) printf "%s%s", toupper(substr($i,1,1)), substr($i,2) }')
(( ${#SNAKE} <= 40 )) || die "screen name '$SNAKE' exceeds Firebase's 40-char limit"

# Warn (don't fail) when the design-system pieces the template uses are missing
for sym in "enum ViewState" "struct StateView" "enum AppSpacing"; do
  grep -rqs --include='*.swift' "$sym" "$ROOT" || echo "warning: '$sym' not found under $ROOT — generated code expects it (see references/mvvm.md, ui-components.md, extensions.md)" >&2
done

mkdir -p "$DIR/Components"

TRACK_LINE=""
$ANALYTICS && TRACK_LINE="        .trackScreen(.${CAMEL})"

cat > "$DIR/${NAME}ViewModel.swift" <<EOF
// Features/$NAME/${NAME}ViewModel.swift
import Observation

@MainActor
@Observable
final class ${NAME}ViewModel {
    // MARK: State
    // TODO: replace String with the real model type
    private(set) var state: ViewState<String> = .idle

    // MARK: Dependencies
    // @ObservationIgnored private let service: SomeServiceProtocol

    init() {}

    // MARK: Intents
    func load() async {
        guard !state.isLoading else { return }
        state = .loading
        // do { state = .loaded(try await service.fetch()) }
        // catch { state = .failed(error.userMessage) }
        state = .loaded("$NAME")
    }
}
EOF

cat > "$DIR/${NAME}View.swift" <<EOF
// Features/$NAME/${NAME}View.swift
import SwiftUI

struct ${NAME}View: View {
    @State private var viewModel: ${NAME}ViewModel

    init(viewModel: ${NAME}ViewModel) {
        _viewModel = State(initialValue: viewModel)
    }

    var body: some View {
        StateView(state: viewModel.state, retry: { await viewModel.load() }) { value in
            ScrollView {
                VStack(alignment: .leading, spacing: AppSpacing.md) {
                    Text(value).font(.app(.title))
                }
                .padding(AppSpacing.md)
            }
        }
        .navigationTitle("$NAME")
        .task { await viewModel.load() }
$TRACK_LINE
    }
}

#Preview {
    NavigationStack {
        ${NAME}View(viewModel: .init())
    }
}
EOF

# Register the analytics screen case automatically
ANALYTICS_NOTE=""
if $ANALYTICS; then
  SCREEN_FILE=$(grep -rls --include='*.swift' "enum AnalyticsScreen" "$ROOT" | head -n 1 || true)
  if [[ -z "$SCREEN_FILE" ]]; then
    ANALYTICS_NOTE="add 'case ${CAMEL} = \"${SNAKE}\"' to AnalyticsScreen (file not found under $ROOT)"
  elif grep -qE "case +${CAMEL}([ =]|$)" "$SCREEN_FILE"; then
    ANALYTICS_NOTE="AnalyticsScreen.${CAMEL} already exists — reused"
  else
    TMP=$(mktemp)
    awk -v line="    case ${CAMEL} = \"${SNAKE}\"" '
      /enum AnalyticsScreen/ { inside = 1 }
      inside && /^}/ { print line; inside = 0 }
      { print }
    ' "$SCREEN_FILE" > "$TMP" && mv "$TMP" "$SCREEN_FILE"
    ANALYTICS_NOTE="added 'case ${CAMEL} = \"${SNAKE}\"' to ${SCREEN_FILE#$ROOT/}"
  fi
fi

echo "Created $DIR/"
echo "  ${NAME}View.swift"
echo "  ${NAME}ViewModel.swift"
echo "  Components/"
[[ -n "$ANALYTICS_NOTE" ]] && echo "Analytics: $ANALYTICS_NOTE"
echo
echo "Next steps:"
echo "  - Add make${NAME}ViewModel() to AppContainer"
echo "  - Add a case to AppRoute + destination in RootView (if navigable)"
echo "  - Create ${NAME}ViewModelTests"
echo "  - Xcode 16+ synchronized folders pick the files up automatically; with classic groups, add them to the target"

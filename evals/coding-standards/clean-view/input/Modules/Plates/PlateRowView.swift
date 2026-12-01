import SwiftUI

struct PlateRowView: View {
    let presentation: PlatePresentation

    var body: some View {
        Text(presentation.title)
            .font(.body)
            .accessibilityLabel(presentation.title)
    }
}

#Preview {
    PlateRowView(presentation: PlatePresentation(entity: PlateEntity(id: "1", number: "ABC-123")))
}

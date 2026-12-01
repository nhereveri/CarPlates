struct PlatePresentation: Equatable, Identifiable {
    let id: String
    let title: String

    init(entity: PlateEntity) {
        id = entity.id
        title = entity.number
    }
}

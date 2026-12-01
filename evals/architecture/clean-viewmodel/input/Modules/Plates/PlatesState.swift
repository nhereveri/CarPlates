enum PlatesState: Equatable {
    case idle
    case loading
    case loaded([PlatePresentation])
    case error(String)
}

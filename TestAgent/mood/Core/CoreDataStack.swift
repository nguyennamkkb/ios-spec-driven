import CoreData

struct CoreDataStack {
    static let shared: CoreDataStack = {
        let stack = CoreDataStack()
        try? ActivityRepository(viewContext: stack.container.viewContext).seedPresetsIfNeeded()
        return stack
    }()

    let container: NSPersistentContainer

    @MainActor
    static let preview: CoreDataStack = {
        let stack = CoreDataStack(inMemory: true)
        let viewContext = stack.container.viewContext
        let repo = ActivityRepository(viewContext: viewContext)
        try? repo.seedPresetsIfNeeded()
        let sampleEntry = MoodEntry(context: viewContext)
        sampleEntry.id = UUID()
        sampleEntry.moodLevel = 4
        sampleEntry.note = "Hôm nay khá ổn!"
        sampleEntry.createdAt = Date()
        if let activities = try? repo.fetchAll() {
            sampleEntry.activities = Set(activities.prefix(2))
        }
        try? viewContext.save()
        return stack
    }()

    init(inMemory: Bool = false) {
        let model = Self.createManagedObjectModel()
        container = NSPersistentContainer(name: "MoodTracker", managedObjectModel: model)
        if inMemory {
            container.persistentStoreDescriptions.first?.url = URL(fileURLWithPath: "/dev/null")
        }
        container.loadPersistentStores { _, error in
            if let error = error as NSError? {
                fatalError("Unresolved Core Data error: \(error), \(error.userInfo)")
            }
        }
        container.viewContext.automaticallyMergesChangesFromParent = true
    }

    private static func createManagedObjectModel() -> NSManagedObjectModel {
        let moodEntryEntity = NSEntityDescription()
        moodEntryEntity.name = "MoodEntry"
        moodEntryEntity.managedObjectClassName = "MoodEntry"

        let moodEntryId = NSAttributeDescription()
        moodEntryId.name = "id"
        moodEntryId.attributeType = .UUIDAttributeType
        moodEntryId.isOptional = false

        let moodLevel = NSAttributeDescription()
        moodLevel.name = "moodLevel"
        moodLevel.attributeType = .integer16AttributeType
        moodLevel.isOptional = false

        let note = NSAttributeDescription()
        note.name = "note"
        note.attributeType = .stringAttributeType
        note.isOptional = true

        let createdAt = NSAttributeDescription()
        createdAt.name = "createdAt"
        createdAt.attributeType = .dateAttributeType
        createdAt.isOptional = false

        moodEntryEntity.properties = [moodEntryId, moodLevel, note, createdAt]

        let createdAtIndex = NSFetchIndexElementDescription(property: createdAt, collationType: .binary)
        let moodEntryIndex = NSFetchIndexDescription(name: "byCreatedAt", elements: [createdAtIndex])
        moodEntryEntity.indexes = [moodEntryIndex]

        let activityEntity = NSEntityDescription()
        activityEntity.name = "Activity"
        activityEntity.managedObjectClassName = "Activity"

        let activityId = NSAttributeDescription()
        activityId.name = "id"
        activityId.attributeType = .UUIDAttributeType
        activityId.isOptional = false

        let activityName = NSAttributeDescription()
        activityName.name = "name"
        activityName.attributeType = .stringAttributeType
        activityName.isOptional = false

        let emoji = NSAttributeDescription()
        emoji.name = "emoji"
        emoji.attributeType = .stringAttributeType
        emoji.isOptional = true

        let isCustom = NSAttributeDescription()
        isCustom.name = "isCustom"
        isCustom.attributeType = .booleanAttributeType
        isCustom.isOptional = false
        isCustom.defaultValue = false

        activityEntity.properties = [activityId, activityName, emoji, isCustom]

        let goalEntity = NSEntityDescription()
        goalEntity.name = "Goal"
        goalEntity.managedObjectClassName = "Goal"

        let goalId = NSAttributeDescription()
        goalId.name = "id"
        goalId.attributeType = .UUIDAttributeType
        goalId.isOptional = false

        let activityIdStr = NSAttributeDescription()
        activityIdStr.name = "activityId"
        activityIdStr.attributeType = .stringAttributeType
        activityIdStr.isOptional = false

        let frequency = NSAttributeDescription()
        frequency.name = "frequency"
        frequency.attributeType = .integer16AttributeType
        frequency.isOptional = false

        let currentCount = NSAttributeDescription()
        currentCount.name = "currentCount"
        currentCount.attributeType = .integer16AttributeType
        currentCount.isOptional = false
        currentCount.defaultValue = 0

        let weekStart = NSAttributeDescription()
        weekStart.name = "weekStart"
        weekStart.attributeType = .dateAttributeType
        weekStart.isOptional = false

        let goalCreatedAt = NSAttributeDescription()
        goalCreatedAt.name = "createdAt"
        goalCreatedAt.attributeType = .dateAttributeType
        goalCreatedAt.isOptional = false

        goalEntity.properties = [goalId, activityIdStr, frequency, currentCount, weekStart, goalCreatedAt]

        let moodEntryActivities = NSRelationshipDescription()
        moodEntryActivities.name = "activities"
        moodEntryActivities.destinationEntity = activityEntity
        moodEntryActivities.minCount = 0
        moodEntryActivities.maxCount = 0
        moodEntryActivities.deleteRule = .nullifyDeleteRule
        moodEntryActivities.isOptional = true
        moodEntryActivities.isOrdered = false

        let activityEntries = NSRelationshipDescription()
        activityEntries.name = "entries"
        activityEntries.destinationEntity = moodEntryEntity
        activityEntries.minCount = 0
        activityEntries.maxCount = 0
        activityEntries.deleteRule = .nullifyDeleteRule
        activityEntries.isOptional = true
        activityEntries.isOrdered = false

        moodEntryActivities.inverseRelationship = activityEntries
        activityEntries.inverseRelationship = moodEntryActivities

        moodEntryEntity.properties.append(moodEntryActivities)
        activityEntity.properties.append(activityEntries)

        let model = NSManagedObjectModel()
        model.entities = [moodEntryEntity, activityEntity, goalEntity]
        return model
    }
}
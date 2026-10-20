-- CreateTable
CREATE TABLE `view` (
    `id` VARCHAR(191) NOT NULL,
    `view_group` ENUM('Product', 'ARTICLE', 'MEMBER') NOT NULL,
    `member_id` VARCHAR(191) NOT NULL,
    `view_ref_id` VARCHAR(191) NOT NULL,
    `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
    `updated_at` DATETIME(3) NOT NULL,

    PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- AddForeignKey
ALTER TABLE `view` ADD CONSTRAINT `view_member_id_fkey` FOREIGN KEY (`member_id`) REFERENCES `member`(`id`) ON DELETE RESTRICT ON UPDATE CASCADE;

-- CreateTable
CREATE TABLE `member` (
    `id` VARCHAR(191) NOT NULL,
    `member_type` ENUM('USER', 'RESTAURANT') NOT NULL DEFAULT 'USER',
    `member_status` ENUM('ACTIVE', 'BLOCK', 'DELETE') NOT NULL DEFAULT 'ACTIVE',
    `member_nick` VARCHAR(191) NOT NULL,
    `member_phone` VARCHAR(191) NOT NULL,
    `member_password` VARCHAR(191) NOT NULL,
    `member_points` INTEGER NOT NULL DEFAULT 0,
    `member_image` VARCHAR(191) NULL,
    `member_address` VARCHAR(191) NULL,
    `member_desc` VARCHAR(191) NULL,
    `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
    `updated_at` DATETIME(3) NOT NULL,

    UNIQUE INDEX `member_member_nick_key`(`member_nick`),
    UNIQUE INDEX `member_member_phone_key`(`member_phone`),
    PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

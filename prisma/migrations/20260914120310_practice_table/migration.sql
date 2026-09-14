/*
  Warnings:

  - You are about to drop the `tests` table. If the table is not empty, all the data it contains will be lost.

*/
-- DropTable
DROP TABLE `tests`;

-- CreateTable
CREATE TABLE `practice` (
    `id` VARCHAR(191) NOT NULL,
    `name` VARCHAR(191) NULL,
    `student` VARCHAR(191) NOT NULL,
    `location` VARCHAR(191) NOT NULL,

    PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

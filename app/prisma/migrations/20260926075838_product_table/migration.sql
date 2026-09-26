-- CreateTable
CREATE TABLE `product` (
    `id` VARCHAR(191) NOT NULL,
    `product_status` ENUM('PAUSE', 'PROCESS', 'DELETE') NOT NULL DEFAULT 'PAUSE',
    `product_collection` ENUM('DISH', 'SALAD', 'DESSERT', 'DRINK', 'OTHER') NOT NULL,
    `product_name` VARCHAR(191) NOT NULL,
    `product_desc` VARCHAR(191) NULL,
    `product_price` DOUBLE NOT NULL,
    `product_left_count` INTEGER NOT NULL,
    `product_size` ENUM('SMALL', 'NORMAL', 'LARGE', 'SET') NOT NULL DEFAULT 'NORMAL',
    `product_volume` ENUM('HALF', 'ONE', 'ONE_POINT_TWO', 'ONE_POINT_FIVE', 'TWO') NOT NULL DEFAULT 'ONE',
    `product_images` JSON NOT NULL,
    `product_views` INTEGER NOT NULL DEFAULT 0,
    `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
    `updated_at` DATETIME(3) NOT NULL,

    UNIQUE INDEX `product_product_name_product_size_product_volume_key`(`product_name`, `product_size`, `product_volume`),
    PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

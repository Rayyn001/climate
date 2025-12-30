-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 21, 2025 at 03:36 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_climate`
--

-- --------------------------------------------------------

--
-- Table structure for table `data_iklim`
--

CREATE TABLE `data_iklim` (
  `id_data` int(11) NOT NULL,
  `id_lokasi` int(11) NOT NULL,
  `tanggal` date NOT NULL,
  `waktu` datetime DEFAULT current_timestamp(),
  `suhu` decimal(5,2) NOT NULL,
  `kelembaban` int(3) NOT NULL,
  `curah_hujan` decimal(5,2) NOT NULL,
  `kualitas_udara` int(3) NOT NULL,
  `kecepatan_angin` decimal(5,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `data_iklim`
--

INSERT INTO `data_iklim` (`id_data`, `id_lokasi`, `tanggal`, `waktu`, `suhu`, `kelembaban`, `curah_hujan`, `kualitas_udara`, `kecepatan_angin`) VALUES
(1, 1, '2025-12-21', '2025-12-21 21:06:22', 31.50, 70, 4.20, 80, 2.30);

-- --------------------------------------------------------

--
WHERE l.nama_lokasi IN (
  'Singkawang','Pontianak','Bengkayang',
  'Landak','Mempawah','Sanggau','Ketapang'
)

-- Table structure for table `emisi_karbon`
--

CREATE TABLE `emisi_karbon` (
  `id_emisi` int(11) NOT NULL,
  `id_lokasi` int(11) NOT NULL,
  `tahun` year(4) NOT NULL,
  `co2` decimal(10,2) NOT NULL,
  `ch4` decimal(10,2) NOT NULL,
  `n2o` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `laporan_bencana`
--

CREATE TABLE `laporan_bencana` (
  `id` int(11) NOT NULL,
  `nama_pelapor` varchar(100) NOT NULL,
  `lokasi` varchar(150) NOT NULL,
  `jenis_laporan` varchar(100) NOT NULL,
  `kondisi_cuaca` varchar(100) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `location`
--

CREATE TABLE `location` (
  `id_lokasi` int(11) NOT NULL,
  `nama_lokasi` varchar(100) NOT NULL,
  `latitude` decimal(9,6) NOT NULL,
  `longitude` decimal(9,6) NOT NULL,
  `daerah` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `location`
--

INSERT INTO `location` (`id_lokasi`, `nama_lokasi`, `latitude`, `longitude`, `daerah`) VALUES
(1, 'Singkawang', 0.907037, 108.987204, 'Kalimantan Barat'),
(2, 'Pontianak', -0.026330, 109.342514, 'Kalimantan Barat'),
(3, 'Bengkayang', 0.822300, 109.477700, 'Kalimantan Barat'),
(4, 'Landak', 0.422600, 109.759200, 'Kalimantan Barat'),
(5, 'Mempawah', 0.316700, 109.150300, 'Kalimantan Barat'),
(6, 'Sanggau', 0.131000, 110.598000, 'Kalimantan Barat'),
(7, 'Ketapang', -1.859328, 109.971617, 'Kalimantan Barat');

-- --------------------------------------------------------

--
-- Table structure for table `peringatan`
--

CREATE TABLE `peringatan` (
  `id_warning` int(11) NOT NULL,
  `id_lokasi` int(11) NOT NULL,
  `tanggal` date NOT NULL,
  `jenis` varchar(50) NOT NULL,
  `level` enum('rendah','sedang','tinggi') NOT NULL,
  `deskripsi` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `email` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `data_iklim`
--
ALTER TABLE `data_iklim`
  ADD PRIMARY KEY (`id_data`),
  ADD KEY `fk_iklim_lokasi` (`id_lokasi`);

--
-- Indexes for table `emisi_karbon`
--
ALTER TABLE `emisi_karbon`
  ADD PRIMARY KEY (`id_emisi`),
  ADD KEY `fk_emisi_lokasi` (`id_lokasi`);

--
-- Indexes for table `laporan_bencana`
--
ALTER TABLE `laporan_bencana`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `location`
--
ALTER TABLE `location`
  ADD PRIMARY KEY (`id_lokasi`);

--
-- Indexes for table `peringatan`
--
ALTER TABLE `peringatan`
  ADD PRIMARY KEY (`id_warning`),
  ADD KEY `fk_warning_lokasi` (`id_lokasi`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `data_iklim`
--
ALTER TABLE `data_iklim`
  MODIFY `id_data` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `emisi_karbon`
--
ALTER TABLE `emisi_karbon`
  MODIFY `id_emisi` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `laporan_bencana`
--
ALTER TABLE `laporan_bencana`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `location`
--
ALTER TABLE `location`
  MODIFY `id_lokasi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `peringatan`
--
ALTER TABLE `peringatan`
  MODIFY `id_warning` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `data_iklim`
--
ALTER TABLE `data_iklim`
  ADD CONSTRAINT `fk_iklim_lokasi` FOREIGN KEY (`id_lokasi`) REFERENCES `location` (`id_lokasi`) ON DELETE CASCADE;

--
-- Constraints for table `emisi_karbon`
--
ALTER TABLE `emisi_karbon`
  ADD CONSTRAINT `fk_emisi_lokasi` FOREIGN KEY (`id_lokasi`) REFERENCES `location` (`id_lokasi`) ON DELETE CASCADE;

--
-- Constraints for table `peringatan`
--
ALTER TABLE `peringatan`
  ADD CONSTRAINT `fk_warning_lokasi` FOREIGN KEY (`id_lokasi`) REFERENCES `location` (`id_lokasi`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

<?php

namespace App\Http\Controllers;

/**
 * @OA\Info(
 *     title="API de Gestión de Vehículos - ICANH",
 *     version="1.0.0",
 *     description="API REST para la gestión de vehículos, marcas y propietarios",
 *     @OA\Contact(
 *         email="admin@icanh.gov.co",
 *         name="ICANH"
 *     )
 * )
 * 
 * @OA\Server(
 *     url="http://localhost:8080",
 *     description="Servidor de desarrollo"
 * )
 * 
 * @OA\Tag(
 *     name="Marcas",
 *     description="Operaciones sobre marcas de vehículos"
 * )
 * 
 * @OA\Tag(
 *     name="Personas",
 *     description="Operaciones sobre personas (propietarios)"
 * )
 * 
 * @OA\Tag(
 *     name="Vehículos",
 *     description="Operaciones sobre vehículos"
 * )
 */
abstract class Controller
{
    //
}

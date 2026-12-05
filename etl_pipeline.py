from project.ecommerce.ETL.extract import extract_all

from project.ecommerce.ETL.transform import (
    create_order_dataset,
    create_customer_summary,
    create_product_summary
)

from project.ecommerce.ETL.validate import validate_orders

from project.ecommerce.ETL.load import (
    save_to_csv,
    truncate_table,
    load_to_mysql
)


def run_pipeline():

    print("\n")
    print("======================================")
    print("       E-COMMERCE ETL PIPELINE")
    print("======================================")

    # ---------------------------------
    # STEP 1: EXTRACT
    # ---------------------------------

    print("\nSTEP 1: EXTRACT")

    data = extract_all()


    # ---------------------------------
    # STEP 2: TRANSFORM
    # ---------------------------------

    print("\nSTEP 2: TRANSFORM")

    order_dataset = create_order_dataset(
        data
    )

    customer_summary = create_customer_summary(
        data
    )

    product_summary = create_product_summary(
        data
    )

    print(
        "Transformation completed successfully."
    )


    # ---------------------------------
    # STEP 3: VALIDATE
    # ---------------------------------

    print("\nSTEP 3: VALIDATE")

    validation = validate_orders(
        order_dataset
    )

    print(validation)

    invalid_orders = validation[
        validation["is_valid"] == False
    ]

    print(
        f"\nInvalid orders: "
        f"{len(invalid_orders)}"
    )


    # ---------------------------------
    # STEP 4: SAVE CSV
    # ---------------------------------

    print("\nSTEP 4: SAVE CSV")

    save_to_csv(
        order_dataset,
        "orders_processed.csv"
    )

    save_to_csv(
        customer_summary,
        "customer_summary.csv"
    )

    save_to_csv(
        product_summary,
        "product_summary.csv"
    )

    save_to_csv(
        validation,
        "order_validation_report.csv"
    )


    # ---------------------------------
    # STEP 5: LOAD MYSQL
    # ---------------------------------

    print("\nSTEP 5: LOAD MYSQL")

    truncate_table(
        "analytics_orders"
    )

    load_to_mysql(
        order_dataset,
        "analytics_orders"
    )


    print("\n")
    print("======================================")
    print("       ETL PIPELINE COMPLETED")
    print("======================================")
    print("\n")


if __name__ == "__main__":

    run_pipeline()